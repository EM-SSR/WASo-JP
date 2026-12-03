"""訳文の markdown に、docs/translation/standard/review.md の「lint」の検査をかける。

textlint の規則は npx で呼び、読点「，」、全角英数字、英数字と和文の間の空白、文末の「だった」は Python で探す。
出力の各行に公用文のルール ID を付ける。使い方は tools/check/README.md にある。
"""
import argparse
import json
import re
import shutil
import subprocess
import tempfile
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CONFIG = HERE / ".textlintrc.json"

# npm view で確かめた版（2026-11-15）。版を上げるときはここと README を直す。
# ja-hiragana-fukushi の版を上げるときは、ja-hiragana-fukushi.yml も新しい版の辞書から作り直す。
PACKAGES = {
    "textlint": "15.8.0",
    "textlint-rule-no-double-negative-ja": "2.0.1",
    "textlint-rule-no-doubled-joshi": "5.1.1",
    "textlint-rule-ja-no-redundant-expression": "4.0.1",
    "textlint-rule-ja-hiragana-keishikimeishi": "1.1.0",
    "textlint-rule-ja-hiragana-fukushi": "1.3.0",
    "textlint-rule-ja-hiragana-hojodoushi": "1.1.0",
    "textlint-rule-joyo-kanji": "0.0.2",
    "textlint-rule-ja-no-mixed-period": "3.0.2",
}

# textlint の規則と公用文のルール ID の対応（review.md の「lint」の表）。
RULE_IDS = {
    "no-double-negative-ja": "Ⅲ-3-コ",
    "no-doubled-joshi": "Ⅲ-3-キ",
    "ja-no-redundant-expression": "Ⅱ-5-ウ-(イ)",
    "ja-hiragana-keishikimeishi": "Ⅰ-1",
    "ja-hiragana-fukushi": "Ⅰ-1",
    "ja-hiragana-hojodoushi": "Ⅰ-1",
    "joyo-kanji": "Ⅰ-1",
    "ja-no-mixed-period": "Ⅰ-5-(1)-ア",
    "prh": "人間に向けた文",
}
# 人間に向けたチャットの文の設定（--chat）。上の規則に、言い換えと二重敬語の辞書 prh-chat.yml を加える。
CHAT_CONFIG = HERE / ".textlintrc.chat.json"
CHAT_PACKAGES = {"textlint-rule-prh": "6.1.1"}

# 平成 22 年の常用漢字表が通用字体にした 4 字。textlint-rule-joyo-kanji の表は改定前で、この 4 字を表にないと判定する。
JOYO_2010_FORMS = "𠮟塡剝頰"

# 繰り返し符号。漢字ではなく、公用文作成の考え方 Ⅰ (2) イ が「々」を使うと定める。textlint-rule-joyo-kanji は漢字として判定する。
REPEAT_MARK = "々"

# 和文の文字。ひらがな、カタカナ（長音符を含む）、漢字
WA = "ぁ-ゖァ-ヺー一-鿿々〆"

# Python で探す検査。(検査名, ルール ID, パターン, メッセージ)
PATTERNS = [
    ("comma", "Ⅰ-5-(1)-ア", re.compile("，"), "読点に「，」がある。読点は「、」にする"),
    ("fullwidth-alnum", "Ⅰ-4-エ", re.compile("[０-９Ａ-Ｚａ-ｚ]+"),
     "全角の英数字がある。英数字は半角にする"),
    ("alnum-space", "Ⅰ-4-エ", re.compile(f"[{WA}][A-Za-z0-9]+[{WA}]?|[A-Za-z0-9]+[{WA}]"),
     "半角の英数字と和文が隣り合っている。間に半角の空白を置く"),
    # 文末と、「が」「ので」などで節が終わる「だった」。「だったら」と、かぎ括弧で引いた語は除く。
    ("past-datta", "Ⅲ-1-ウ",
     re.compile(f"[{WA}A-Za-z0-9]{{0,6}}(?<!「)だった(?=$|[^{WA}]|が|けれど|けど|ので|のに|から|し|と)"),
     "過去の文末が「だった」である。「であった」か動詞の過去形にする"),
]


def run_textlint(paths, chat=False):
    # textlint は拡張子でプラグインを選び、.qmd を読まない。.qmd は一時的な .md に写して検査し、結果を元のパスに戻す。
    with tempfile.TemporaryDirectory() as tmp:
        origin = {}
        for i, path in enumerate(paths):
            if path.suffix == ".qmd":
                copy = Path(tmp) / f"{i}-{path.stem}.md"
                shutil.copyfile(path, copy)
                origin[copy.resolve()] = path
        packages, config = ({**PACKAGES, **CHAT_PACKAGES}, CHAT_CONFIG) if chat else (PACKAGES, CONFIG)
        return _textlint([next((c for c, o in origin.items() if o == p), p) for p in paths], origin, packages, config)


def _textlint(paths, origin, packages, config):
    # Windows では拡張子のない npx（sh のスクリプト）も見つかるので、npx.cmd を先に探す
    npx = (sys.platform == "win32" and shutil.which("npx.cmd")) or shutil.which("npx")
    if npx is None:
        raise SystemExit("npx が見つからない。Node.js を入れる")
    cmd = [npx, "--yes"]
    for name, version in packages.items():
        cmd += ["-p", f"{name}@{version}"]
    cmd += ["textlint", "--config", str(config), "--format", "json", *map(str, paths)]
    # npx のエラーは Windows では cp932 で出ることがあるので、読めない字は置き換える
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    # textlint は指摘があると終了コード 1 を返す。2 以上は実行の失敗。
    if proc.returncode not in (0, 1) or not proc.stdout.strip():
        sys.stderr.write(proc.stderr or "")
        raise SystemExit(f"textlint の実行に失敗した（終了コード {proc.returncode}）")
    findings = []
    for result in json.loads(proc.stdout):
        path = Path(result["filePath"])
        lines = path.read_text(encoding="utf-8").splitlines()
        path = origin.get(path.resolve(), path)
        for m in result["messages"]:
            if m["ruleId"] == "joyo-kanji" and any(c in m["message"] for c in JOYO_2010_FORMS + REPEAT_MARK):
                continue
            findings.append({
                "file": path,
                "line": m["line"],
                "column": m["column"],
                "rule": RULE_IDS.get(m["ruleId"], "?"),
                "check": m["ruleId"],
                "message": m["message"].strip().splitlines()[0],
                "quote": sentence_at(lines, m["line"], m["column"]),
            })
    return findings


def sentence_at(lines, lineno, column):
    """textlint の範囲は 1 字のことが多いので、その位置を含む文を引用にする。"""
    if not 1 <= lineno <= len(lines):
        return ""
    line = lines[lineno - 1]
    start = line.rfind("。", 0, column - 1) + 1
    end = line.find("。", column - 1)
    return line[start:] if end < 0 else line[start:end + 1]


def mask_code(text):
    """コードブロック、インラインコード、数式、URL を空白に替える。行と列の位置は変えない。"""
    def blank(m):
        return re.sub(r"[^\n]", " ", m.group(0))
    text = re.sub(r"^(```|~~~).*?^\1[^\n]*$", blank, text, flags=re.M | re.S)
    text = re.sub(r"`[^`\n]+`", blank, text)
    text = re.sub(r"\$\$.*?\$\$", blank, text, flags=re.S)
    text = re.sub(r"\$[^$\n]+\$", blank, text)
    text = re.sub(r"https?://[^\s)>\]」）]+", blank, text)
    # リンク先の相対パスも URL として扱う
    return re.sub(r"(?<=\])\([^)\s]*\)", blank, text)


def run_patterns(path):
    text = mask_code(path.read_text(encoding="utf-8"))
    findings = []
    for lineno, line in enumerate(text.splitlines(), 1):
        for check, rule, pattern, message in PATTERNS:
            for m in pattern.finditer(line):
                findings.append({
                    "file": path, "line": lineno, "column": m.start() + 1,
                    "rule": rule, "check": check,
                    "message": f"{message}：{m.group(0)}",
                    "quote": m.group(0),
                })
    return findings


def display_path(path):
    try:
        return path.resolve().relative_to(Path.cwd().resolve()).as_posix()
    except ValueError:
        return path.as_posix()


def main():
    parser = argparse.ArgumentParser(description="訳文の markdown に公用文の lint をかける")
    parser.add_argument("files", nargs="+", type=Path)
    parser.add_argument("--json", action="store_true", help="結果を JSON で出す")
    parser.add_argument("--no-textlint", action="store_true", help="Python の検査だけを行う")
    parser.add_argument("--chat", action="store_true", help="人間に向けたチャットの文の設定 .textlintrc.chat.json を使う")
    args = parser.parse_args()

    missing = [p for p in args.files if not p.is_file()]
    if missing:
        raise SystemExit(f"ファイルがない：{', '.join(map(str, missing))}")

    findings = [] if args.no_textlint else run_textlint(args.files, args.chat)
    for path in args.files:
        findings += run_patterns(path)
    for f in findings:
        f["file"] = display_path(f["file"])
    findings.sort(key=lambda f: (f["file"], f["line"], f["column"]))

    sys.stdout.reconfigure(encoding="utf-8")
    if args.json:
        json.dump(findings, sys.stdout, ensure_ascii=False, indent=2)
        print()
    else:
        for f in findings:
            print(f"{f['file']}:{f['line']}:{f['column']}: [{f['rule']}] {f['check']}: {f['message']}")
        print(f"{len(findings)} 件")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
