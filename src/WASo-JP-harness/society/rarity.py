"""語の珍しさ s(q) を KenLM の 5-gram で求め、しきい値 θ を超えた語を返す。

式は docs/society/formalization.md の「強いルールの検査」にある。
重みの出典と取り方は models/README.md、θ は次のコマンドで data/rarity.json に書く。

    cd src/WASo-JP-harness
    python -m society.rarity calibrate
"""
import argparse
import json
import re
import statistics
import sys
from functools import cache
from pathlib import Path

import kenlm
import sentencepiece

HARNESS = Path(__file__).resolve().parents[1]
ROOT = HARNESS.parents[1]
MODEL_DIR = HARNESS / "models" / "kenlm"
THETA_FILE = HARNESS / "data" / "rarity.json"
GLOSSARY = ROOT / "docs" / "md-ref" / "glossary.md"
CALIBRATION_DIR = ROOT / "docs" / "md-ref" / "Official-Docs-JP"
PERCENTILE = 99.9

# cc_net の text_normalizer.py の UNICODE_PUNCT。モデルの学習データはこの置換を通っている。
UNICODE_PUNCT = {
    "，": ",", "。": ".", "、": ",", "„": '"', "”": '"', "“": '"', "«": '"', "»": '"',
    "１": '"', "」": '"', "「": '"', "《": '"', "》": '"', "´": "'", "∶": ":", "：": ":",
    "？": "?", "！": "!", "（": "(", "）": ")", "；": ";", "–": "-", "—": " - ", "．": ". ",
    "～": "~", "’": "'", "…": "...", "━": "-", "〈": "<", "〉": ">", "【": "[", "】": "]",
    "％": "%", "►": "-",
}
DIGIT = re.compile(r"\d")
NON_PRINTING = re.compile("[\x00-\x1f\x7f-\x9f]")

# 採点の前に空白に替える markdown の部分。「|」は表のセルを文として分けるために改行に替える。
MASKS = [
    (re.compile(r"^(```|~~~).*?^\1[^\n]*$", re.MULTILINE | re.DOTALL), " "),
    (re.compile(r"`[^`\n]+`"), " "),
    (re.compile(r"\$\$.*?\$\$", re.DOTALL), " "),
    (re.compile(r"\$[^$\n]+\$"), " "),
    (re.compile(r"https?://[^\s)>\]」）]+"), " "),
    (re.compile(r"(?<=\])\([^)\s]*\)"), " "),
    (re.compile(r"<!--.*?-->", re.DOTALL), " "),
    (re.compile(r"</?[A-Za-z][^>\n]*>"), " "),
    (re.compile(r"^\s*\|?\s*:?-{3,}.*$", re.MULTILINE), " "),
    (re.compile(r"^\s*(?:#{1,6}|>|[-*+]|\d+\.)(?=\s)", re.MULTILINE), " "),
    (re.compile(r"\*\*|__|[\[\]]"), " "),
    (re.compile(r"\|"), "\n"),
]

RULE_ID = re.compile(
    r"(?:基|[ⅠⅡⅢ])(?:-(?:\d+|\(\d+\)|\([ア-ン]\)|[ア-ン](?![ァ-ヺー])))+"
    r"(?:、(?:\([ア-ン]\)|[ア-ン](?![ァ-ヺー])))*"
)
# 採点は行（段落と表のセル）ごとに行う。cc_net の学習データの 1 行は段落で、
# 文ごとに <s> を置くと「しかし」などの文頭の語の s が 8 を超える。
LINE = re.compile(r"[^\n]+")


def prose(text):
    """コード、数式、URL、markdown の記号を空白に替える。文字の位置は変えない。"""
    for pattern, fill in MASKS:
        text = pattern.sub(lambda m, f=fill: re.sub(r"[^\n]", f, m.group(0)), text)
    return text


@cache
def models():
    """KenLM と SentencePiece のモデル。読込みはプロセスで 1 回にする。"""
    lm = kenlm.Model(str(MODEL_DIR / "ja.arpa.bin"))
    sp = sentencepiece.SentencePieceProcessor(model_file=str(MODEL_DIR / "ja.sp.model"))
    return lm, sp


@cache
def theta():
    if not THETA_FILE.is_file():
        raise RuntimeError(f"{THETA_FILE} を先に作る。src/WASo-JP-harness で "
                           "python -m society.rarity calibrate を実行する")
    return json.loads(THETA_FILE.read_text(encoding="utf-8"))["theta"]


@cache
def glossary_pattern():
    """用語集の英語と訳語の列の語。「、」で並べた語は分ける。"""
    terms = set()
    for line in GLOSSARY.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 4 or cells[0] in ("英語", "") or set(cells[0]) <= set("-: "):
            continue
        terms.update(t.strip() for t in cells[0].split("、"))
        terms.add(cells[1])
    terms.discard("")
    alternatives = sorted(map(re.escape, terms), key=len, reverse=True)
    # 英字の語は単語の境界で当てる
    return re.compile(f"(?<![A-Za-z])(?:{'|'.join(alternatives)})(?![A-Za-z])", re.IGNORECASE)


def normalize(line):
    """cc_net の正規化（小文字化、数字を 0、句読点の置換）を 1 字ずつ行う。

    返り値は正規化した行と、その各文字の元の位置。
    """
    chars, origin = [], []
    for i, c in enumerate(line):
        # WASo-JP は半角の英数字と和文の間に空白を置くが、学習データの Wikipedia は「1回目」と書く。
        # この空白を残すと、空白の後の語の確率が下がり、ありふれた語が珍しい語になる。
        if c == " " and 0 < i < len(line) - 1 and is_cjk_gap(line[i - 1], line[i + 1]):
            continue
        out = c.lower()
        out = DIGIT.sub("0", out)
        out = "".join(UNICODE_PUNCT.get(ch, ch) for ch in out)
        out = NON_PRINTING.sub("", out)
        chars.append(out)
        origin += [i] * len(out)
    return "".join(chars), origin


def is_cjk_gap(left, right):
    ascii_alnum = lambda c: c.isascii() and c.isalnum()
    cjk = lambda c: char_type(c) in ("hiragana", "katakana", "kanji")
    return (ascii_alnum(left) and cjk(right)) or (cjk(left) and ascii_alnum(right))


def char_type(c):
    if "ぁ" <= c <= "ゖ":
        return "hiragana"
    if "ァ" <= c <= "ヺ" or c == "ー":
        return "katakana"
    if "一" <= c <= "鿿" or c in "々〆":
        return "kanji"
    if c.isdigit():
        return "digit"
    if c.isalpha():
        return "latin"
    return "symbol"


def line_words(line):
    """行の語と s(q) を返す。語はピースを ▁ と文字種の変わり目でまとめたもの。

    返り値は (開始, 終了, s(q)) の一覧。位置は line の中の文字の位置。
    """
    lm, sp = models()
    norm, origin = normalize(line)
    enc = sp.encode_as_offset_mapping(norm)
    result = []
    for begin, end, word_pieces, body in group_words(enc["pieces"], enc["offsets"]):
        # 英字の語は日本語の Wikipedia の確率では測れないので、和文の語に当てる。
        # 英字の語が読み手に通じるかは、弱いルールのエディターが Ⅱ-3 で判定する。
        # ひらがなだけの並びは語彙ではなく助詞や活用の続きなので、漢字かカタカナを含む語に当てる。
        if end <= begin or not any(char_type(c) in ("katakana", "kanji") for c in body):
            continue
        # 語のなじみは、前後の文脈を外し、語の中のピースだけで測る。
        # 文脈ごと採点すると、行の頭の「その後」のようなありふれた語の値が上がる。
        s = max(-logp for logp, _, _ in lm.full_scores(" ".join(word_pieces), bos=False, eos=False))
        result.append((origin[begin], origin[end - 1] + 1, s))
    return result


def group_words(pieces, offsets):
    """ピースを、▁ と文字種の変わり目で語にまとめる。[開始, 終了, ピースの列, 語] の列を返す。"""
    words, last, boundary = [], None, True
    for piece, (begin, end) in zip(pieces, offsets, strict=False):
        body = piece.lstrip("▁")
        if not body:
            # 「▁」だけのピースは語の区切りとして扱う。
            boundary = True
            continue
        if boundary or piece.startswith("▁") or char_type(body[0]) != char_type(last):
            words.append([begin, end, [body], body])
        else:
            words[-1][1] = end
            words[-1][2].append(body)
            words[-1][3] += body
        last, boundary = body[-1], False
    return words


def scored_words(text):
    """text の全ての語の (引用, s(q), 行番号)。コード、URL、ルール ID、用語集の語は外す。"""
    body = prose(text)
    excluded = bytearray(len(text))
    for pattern in (RULE_ID, glossary_pattern()):
        for m in pattern.finditer(body):
            excluded[m.start():m.end()] = b"\x01" * (m.end() - m.start())
    result = []
    for m in LINE.finditer(body):
        line = m.group(0)
        if not line.strip():
            continue
        for begin, end, s in line_words(line):
            start, stop = m.start() + begin, m.start() + end
            while start < stop and text[start].isspace():
                start += 1
            if any(excluded[start:stop]):
                continue
            result.append((text[start:stop], s, text.count("\n", 0, start) + 1))
    return result


def rare_words(text, with_line=False):
    """s(q) > θ の語。with_line を真にすると、(引用, s(q), 行番号) で返す。"""
    limit = theta()
    return [w if with_line else w[:2] for w in scored_words(text) if w[1] > limit]


def calibrate():
    """Official-Docs-JP の全ての文の s(q) の 99.9 パーセンタイルを θ として書く。"""
    files = sorted(CALIBRATION_DIR.rglob("*.md"))
    values = []
    for path in files:
        values += [s for _, s, _ in scored_words(path.read_text(encoding="utf-8"))]
    # n=1000 の 999 番目の分点が 99.9 パーセンタイル。inclusive は numpy の linear と同じ。
    value = statistics.quantiles(values, n=1000, method="inclusive")[-1]
    record = {
        "theta": round(value, 4),
        "percentile": PERCENTILE,
        "words": len(values),
        "files": len(files),
        "source": CALIBRATION_DIR.relative_to(ROOT).as_posix(),
        "model": "mrorii/kenlm wikipedia/ja.arpa.bin, ja.sp.model",
    }
    THETA_FILE.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return record


def main():
    parser = argparse.ArgumentParser(description="語の珍しさ s(q) を求める")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("calibrate", help="θ を求めて data/rarity.json に書く")
    rare = sub.add_parser("rare", help="ファイルの珍しい語を出す")
    rare.add_argument("file", type=Path)
    args = parser.parse_args()

    sys.stdout.reconfigure(encoding="utf-8")
    if args.command == "calibrate":
        print(json.dumps(calibrate(), ensure_ascii=False, indent=2))
    else:
        for quote, s, line in rare_words(args.file.read_text(encoding="utf-8"), with_line=True):
            print(f"{args.file}:{line}: {s:.2f} {quote}")


if __name__ == "__main__":
    main()
