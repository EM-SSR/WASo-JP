"""禁止の語を、活用の形ごとに分野の標準の用語へ置き換える。

置き換えは、動詞の活用の形（終止形、連用形、て形、た形、未然形）ごとの対応表で行う。対応表にない用法は置き換えず、
scan.py の結果に残る。残った箇所は、書き手が文脈を読んで修正する。リポジトリーのルートで、次のように実行する。

    py -3.12 src/WASo-JP-harness/society/vocabulary.py ファイル ...

コードの区間（`` と ``` の中）は置き換えない。
"""
import re
import sys
from pathlib import Path

# 一段の動詞の語幹 → 漢語の語幹。「語幹+る」は「漢語+する」、「語幹+た」は「漢語+した」になる。
ICHIDAN = {"決め": "決定", "確かめ": "確認", "分け": "分割", "始め": "開始", "並べ": "列挙", "数え": "計数",
           "終え": "完了", "止め": "停止", "調べ": "調査", "見付け": "検出",
           "見つけ": "検出", "組み立て": "構築", "定め": "規定"}
# 「られ」は受け身と可能の両方の意味を持ち、置き換える先が決定できないので、置き換えない
ICHIDAN_FORMS = [("る", "する"), ("た", "した"), ("て", "して"), ("ない", "しない"), ("ず", "せず"),
                 ("させ", "させ"), ("よう", "しよう"), ("れば", "すれば"), ("ます", "します"), ("", "し")]
# 五段の動詞：(語幹, 終止形の語尾, 連用形の語尾, 音便の語尾, 未然形の語尾) → 漢語の語幹
GODAN = {("選", "ぶ", "び", "ん", "ば"): "選択", ("測", "る", "り", "っ", "ら"): "測定",
         ("渡", "す", "し", "し", "さ"): "指定", ("動か", "す", "し", "し", "さ"): "実行",
         ("残", "す", "し", "し", "さ"): "保持", ("消", "す", "し", "し", "さ"): "削除",
         ("試", "す", "し", "し", "さ"): "試行", ("直", "す", "し", "し", "さ"): "修正",
         ("足", "す", "し", "し", "さ"): "追加", ("書き出", "す", "し", "し", "さ"): "出力",
         ("走ら", "せる", "せ", "せ", "せ"): "実行", ("やり直", "す", "し", "し", "さ"): "再実行",
         ("書き直", "す", "し", "し", "さ"): "改訂", ("出し直", "す", "し", "し", "さ"): "再送信",
         ("読み直", "す", "し", "し", "さ"): "再読み込み", ("組み直", "す", "し", "し", "さ"): "再構成"}
# 自動詞の形：「決まる」は「決定される」、「終わる」は「完了する」、「始まる」は「開始される」、「止まる」は「停止する」
INTRANSITIVE = {"決ま": ("決定さ", "れ"), "始ま": ("開始さ", "れ"), "終わ": ("完了", None), "止ま": ("停止", None)}
NOUNS = {"決め方": "決定の方法", "決まり": "規則", "中身": "内容", "見本": "例", "要る": "必要である", "書き出し": "出力",
         "書き出し、": "出力し、", "やり直し": "再実行", "やり直し、": "再実行し、", "やり直しの": "再実行の",
         "書き出し直し": "再出力し", "書き出し直す": "再出力する", "書き出し直して": "再出力して", "書き出し直した": "再出力した"}
# 「〜し直す」は、やり直す意味の複合動詞なので、「再〜する」にする（例：承認し直す → 再承認する）
REDO = re.compile(r"([一-龥ァ-ヶー]{2,})し直(す|した|して|さ|し)")
REDO_TAIL = {"す": "する", "した": "した", "して": "して", "さ": "さ", "し": "し"}
CODE = re.compile(r"```.*?```|`[^`\n]*`", re.DOTALL)
ALLOWED = ("見直", "取り決め", "受け止め", "引き渡", "切り分け", "見分け", "振り分け", "仕分け", "使い分け", "取り消", "打ち消",
           "試し読み", "正直", "素直", "直接", "直前", "直後", "直下", "直列", "直線", "直交",
           # 漢語の中の「消し」「足す」「渡し」を置き換えると、語が壊れる（例：取消し → 取削除し、不足する → 不追加するる）
           "取消", "不足", "補足", "満足", "充足", "発足", "解消", "抹消", "受渡", "引渡", "譲渡", "見え消し")
# 動詞の連用形と禁止の語の動詞の複合動詞。後の動詞だけを置き換えると、語が壊れる（例：数え直す → 数え修正する）
COMPOUNDS = {"数え直す": "再計数する", "数え直した": "再計数した", "数え直し": "再計数し", "言い直す": "言い換える",
             "言い直し": "言い換え", "送り直す": "再送信する", "入れ直す": "再インストールする", "描き直す": "再描画する",
             "読み込み直す": "再読み込みする", "書き終えた": "記述を完了した", "書き終える": "記述を完了する",
             "書き始める": "記述を開始する", "書き足して": "追記して", "書き足した": "追記した", "付け足された": "追加された",
             "使い終えた": "使用を完了した", "呼び分ける": "区別して呼ぶ", "開き直し": "再度開き"}


def pairs():
    """(置き換える前の文字列, 後の文字列) の列。長い文字列から先に置き換える。"""
    out = []
    for stem, kango in ICHIDAN.items():
        if kango is None:
            continue
        out += [(stem + a, kango + b) for a, b in ICHIDAN_FORMS if a]
        out.append((stem + "方", kango + "の方法"))
    out += [("作り直す", "再作成する"), ("作り直した", "再作成した"), ("作り直して", "再作成して"), ("作り直し", "再作成し")]
    for (stem, end, cont, onbin, neg), kango in GODAN.items():
        past = "だ" if end == "ぶ" else "た"
        te = "で" if end == "ぶ" else "て"
        out += [(stem + end, kango + "する"), (stem + onbin + past, kango + "した"), (stem + onbin + te, kango + "して"),
                (stem + neg + "ない", kango + "しない"), (stem + neg + "れ", kango + "され"), (stem + cont, kango + "し"),
                (stem + cont + "方", kango + "の方法")]
    for stem, (kango, passive) in INTRANSITIVE.items():
        tail = "れ" if passive else ""
        base = kango + ("れる" if passive else "する")
        out += [(stem + "る", base), (stem + "った", kango + tail + ("た" if passive else "した")),
                (stem + "って", kango + tail + ("て" if passive else "して")),
                (stem + "らない", kango + ("れない" if passive else "しない"))]
    # 名詞と複合動詞の対応が、同じ文字列の動詞の形より優先する
    table = dict(out)
    table.update(NOUNS)
    table.update(COMPOUNDS)
    return sorted(table.items(), key=lambda p: -len(p[0]))


def convert(text):
    """コードの区間の外の文字列を置き換える。正しい複合語（ALLOWED）は置き換えない。"""
    table = pairs()
    pieces, last = [], 0
    for m in CODE.finditer(text):
        pieces += [(text[last:m.start()], True), (m.group(0), False)]
        last = m.end()
    pieces.append((text[last:], True))
    out = []
    for piece, prose in pieces:
        if prose:
            masks = {f"\x00{i}\x00": w for i, w in enumerate(ALLOWED)}
            for key, w in masks.items():
                piece = piece.replace(w, key)
            piece = REDO.sub(lambda m: "再" + m.group(1) + REDO_TAIL[m.group(2)], piece)
            for a, b in table:
                piece = piece.replace(a, b)
            for key, w in masks.items():
                piece = piece.replace(key, w)
        out.append(piece)
    return "".join(out)


def main(args):
    for name in args:
        path = Path(name)
        # 改行の形（LF か CRLF）を保つため、バイト列で読み書きする
        text = path.read_bytes().decode("utf-8")
        new = convert(text)
        if new != text:
            path.write_bytes(new.encode("utf-8"))
            print(f"置き換えた：{path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
