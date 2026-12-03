"""購入した本文のユニットを、docs/md-ref/WAISO-JP/{群}/{規格}/ に書く（決定 64）。

standards.py が、units.jsonl と batches.json を書いた後に呼ぶ。購入した本文のユニットの .md は、
.work/units/waiso/ には書かず、ここに書く。ファイル名は「{ユニットの ID}.en.md」である。ID の「#」は「-」にする。
訳文（{ユニットの ID}.qmd）と同じディレクトリーに置いても、Quarto が書く HTML の名前が重ならない。

規格のディレクトリーの直下の要素が 32 個を超えるときは（構造の規則 D-2）、ユニットを次のディレクトリーに分ける。

- 目次とまえがきなど：front-matter/
- 箇条 N：clause-N/。32 個を超えるときは、さらに細分箇条ごとに clause-N-M/ に分け、細分箇条を持たない
  用語の項が並ぶときは、項の番号の範囲ごとに clause-N-entries-a-b/ に分ける
- 附属書 X：annex-x/
- ASD-STE100 の節 N：section-N/

各ディレクトリーの README.md に、ユニットの一覧を書く。README.md の一覧は、印の行の間だけを書き直す。
印の外の文（和訳の理由の記録など）は、書き直さない。
"""
import re
from collections import OrderedDict
from datetime import date
from pathlib import Path

import vocabulary_list
from docs_mg_math_texts import PURCHASED
from waiso_units import ROOT, slug

MD_REF = ROOT / "docs/md-ref/WAISO-JP"
# 用語の一覧（vocabulary_list.py）を置く規格と、その購入した本文の TextDoc
VOCABULARY = {d.std_id: d for d in PURCHASED if d.std_id == "ISO/IEC/IEEE 24765"}
LIMIT = 32
CHUNK = 30
BEGIN = "<!-- ユニットの一覧の始まり。tools/segment/md_ref_units.py が書き直す -->"
END = "<!-- ユニットの一覧の終わり -->"
HEAD = "<!-- id: "

# 群のディレクトリーの README.md の題名に使う、群の名前。
GROUP_NAMES = {
    "docs-writing": "ドキュメントの書き方",
    "mg-planning": "プロジェクトの計画とレビュー",
    "sw-vocabulary": "ソフトウェアの用語",
    "math-numerics": "数値計算",
    "math-formal-specification": "形式仕様記述と構文の記法",
    "math-markup": "数式の記述言語",
}
KIND_NAMES = {"toc": "目次", "scope": "適用範囲", "terms": "用語と定義", "body": "本文",
              "foreword-changes": "まえがきの変更点", "catalog-abstract": "販売ページの概要",
              "introduction": "序文"}


def top_key(uid):
    """ユニットの ID から、規格のディレクトリーの直下のディレクトリーの名前を決める。"""
    uid = uid.split("#")[0]
    if uid in ("toc", "foreword-changes", "general-introduction", "scope"):
        return "front-matter"
    m = re.match(r"^(?:section|rule)-(\d+)", uid)
    if m:
        return f"section-{m.group(1)}"
    m = re.match(r"^(\d+)", uid)
    if m:
        return f"clause-{m.group(1)}"
    m = re.match(r"^(?:annex-([a-z])|([A-Z])\.)", uid)
    if m:
        return f"annex-{(m.group(1) or m.group(2)).lower()}"
    m = re.match(r"^cor(\d+)-", uid)
    if m:
        return f"corrigendum-{m.group(1)}"
    return uid.split("#")[0]


def numbers(uid):
    return uid.split("#")[0].split(".")


def place(units, prefix, depth):
    """units を、直下の要素が LIMIT 個以下のディレクトリーに分ける。戻り値は {ユニットの ID: ディレクトリー}。

    depth は、細分箇条で分けるときに見る ID の番号の位置である。
    """
    if len(units) + 1 <= LIMIT:
        return {u.id: prefix for u in units}
    sub = OrderedDict()
    for u in units:
        parts = numbers(u.id)
        key = parts[depth] if len(parts) > depth else None
        sub.setdefault(key, []).append(u)
    heads = sub.pop(None, [])
    if sub and max(len(v) for v in sub.values()) > 1:
        out, first = {}, True
        for key, group in sub.items():
            out.update(place((heads if first else []) + group, f"{prefix}-{key}", depth + 1))
            first = False
        return out
    # 細分箇条を持たない項が並ぶ。項の番号の範囲で分ける。
    entries = [g[0] for g in sub.values()]
    out = {}
    for k in range(0, len(entries), CHUNK):
        chunk = entries[k:k + CHUNK]
        lo, hi = numbers(chunk[0].id)[depth], numbers(chunk[-1].id)[depth]
        name = f"{prefix}-entries-{lo}-{hi}"
        out.update({u.id: name for u in (heads if k == 0 else []) + chunk})
    return out


def layout(units):
    """規格のユニットのディレクトリーを決める。直下に収まるときは、全て空の文字列にする。"""
    if len(units) + 1 <= LIMIT:
        return {u.id: "" for u in units}
    groups = OrderedDict()
    for u in units:
        groups.setdefault(top_key(u.id), []).append(u)
    out = {}
    for key, group in groups.items():
        out.update(place(group, key, 1))
    return out


def file_name(u):
    return u.id.replace("#", "-") + ".en.md"


def write_block(path, title, intro, rows, refs):
    """README.md の、印の行の間の一覧を書き直す。

    ファイルがなければ、題名、範囲、参照するドキュメント、ユニットの一覧、変更の履歴の節を書く。
    refs は、参照するドキュメントの表の (リンクの文字, リンク先, 内容) の列である。
    """
    block = "\n".join([BEGIN, "", *rows, "", END])
    if path.exists():
        text = path.read_text(encoding="utf-8")
        if BEGIN in text and END in text:
            before, rest = text.split(BEGIN, 1)
            text = before + block + rest.split(END, 1)[1]
        else:
            text = text.rstrip("\n") + "\n\n" + block + "\n"
    else:
        ref_rows = "\n".join(f"| [{name}]({href}) | {desc} |" for name, href, desc in refs)
        text = (f"# {title}\n\n## 範囲\n\n{intro}\n\n## 参照するドキュメント\n\n| ドキュメント | 内容 |\n|---|---|\n"
                f"{ref_rows}\n\n## 一覧\n\n{block}\n\n## 変更の履歴\n\n| 日付 | 変更 |\n|---|---|\n"
                f"| {date.today().isoformat()} | 最初の版 |\n")
    path.write_text(text, encoding="utf-8")


def std_refs(up):
    """規格のディレクトリーの README.md の、参照するドキュメント。up は docs/ までの「../」の列である。"""
    return [("Docs、MG、Math の規格の原文の範囲", f"{up}waiso/translation-docs-management-math.md",
             "ユニットにした範囲と、検査と規則が根拠にする節"),
            ("docs-management-math-standards.md", f"{up}../tools/segment/docs-management-math-standards.md",
             "原文をユニットに分ける方法"),
            ("WAISO-JP の内容の一覧", f"{up}md-ref/WAISO-JP/README.md", "購入した本文のユニットの置き方")]


def unit_rows(units):
    rows = ["| ファイル | ユニットの ID | 種類 | 語数 | 原文の行 |", "|---|---|---|---:|---|"]
    for u in units:
        rows.append(f"| {file_name(u)} | {u.id} | {KIND_NAMES.get(u.type, u.type)} | {u.words} | {u.first}–{u.last} |")
    return rows


def std_intro(std, source):
    return (f"このディレクトリーには、{std['id']} の購入した本文から取り出した、原文のユニットを置く。{std['id']} の表題は"
            f"「{std['title']}」で、版は {std['edition']}である。"
            f"原文は、決定 52 で入手した PDF から pdftotext で取り出したテキスト（.work/waiso-auth/purchased/text/"
            f"{Path(source).name}）である。ユニットにした範囲は、translation-docs-management-math.md にある。"
            f"分け方は、tools/segment/docs-management-math-standards.md にある。和訳は、既定では作らない（決定 64）。和訳したユニットがあるときは、ユニットごとの"
            f"和訳の理由を、節「一覧」の後に書く。\n\n1 ユニットを 1 ファイルにした。ファイル名は「ユニットの ID.en.md」である。"
            f"ファイルの先頭のコメントには、次の値を書いた。\n\n- ユニットの ID\n- 種類\n- 語数\n- 原文の行の範囲")


def clean_old(std_dir):
    """前の実行で書いたユニットのファイルを消す。先頭がユニットのコメントで始まる .en.md だけを消す。"""
    if not std_dir.exists():
        return
    for p in std_dir.rglob("*.en.md"):
        if p.read_text(encoding="utf-8").startswith(HEAD):
            p.unlink()


def write_standard(std, units):
    """1 規格のユニットのファイルと、規格とその下のディレクトリーの README.md を書く。"""
    std_dir = MD_REF / std["group"] / slug(std["id"])
    clean_old(std_dir)
    dirs = layout(units)
    by_dir = OrderedDict()
    for u in units:
        by_dir.setdefault(dirs[u.id], []).append(u)
        path = std_dir / dirs[u.id] / file_name(u)
        path.parent.mkdir(parents=True, exist_ok=True)
        head = (f"{HEAD}{u.id} | standard: {u.standard} | kind: {u.type} | words: {u.words}"
                f" | source: {u.source} 行 {u.first}–{u.last} -->\n\n")
        path.write_text(head + u.text + "\n", encoding="utf-8")
    title = f"{std['id']} の原文のユニットの一覧"
    if std["id"] in VOCABULARY:
        files = {u.id: (Path(dirs[u.id]) / file_name(u)).as_posix() for u in units}
        n = vocabulary_list.write(std_dir, VOCABULARY[std["id"]], files)
        extra = ["", f"[{vocabulary_list.FILE_NAME}]({vocabulary_list.FILE_NAME}) は、{std['id']} の箇条 3 の"
                     f"全ての項目（{n:,} 個）の番号と用語の一覧である。"]
    else:
        extra = []
    if list(by_dir) == [""]:
        write_block(std_dir / "README.md", title, std_intro(std, units[0].source), unit_rows(units) + extra,
                    std_refs("../../../../"))
        return
    rows = ["| ディレクトリー | 最初のユニット | 最後のユニット | ユニットの数 |", "|---|---|---|---:|"]
    for d, us in by_dir.items():
        rows.append(f"| [{d}/]({d}/README.md) | {us[0].id} | {us[-1].id} | {len(us)} |")
        write_block(std_dir / d / "README.md", f"{title}：{d}",
                    f"この README.md は、{std['id']} の原文のユニットのうち、このディレクトリーに置いたユニットの一覧である。"
                    f"並びは原文の順である。", unit_rows(us),
                    [(f"{std['id']} の原文のユニットの一覧", "../README.md", "規格のディレクトリーの一覧")]
                    + std_refs("../../../../../"))
    intro = (std_intro(std, units[0].source) + f"\n\nユニットは {len(units)} 個ある。全てを直下に置くと、要素が 32 個を"
             f"超える（構造の規則 D-2）。そのため、目次、箇条、附属書、節ごとにディレクトリーを分けた。")
    write_block(std_dir / "README.md", title, intro, rows + extra, std_refs("../../../../"))


def write_group(group, stds):
    """群のディレクトリーの README.md に、購入した本文のユニットを置いた規格の一覧を書く。"""
    rows = ["| 規格 | ディレクトリー | ユニットの一覧 |", "|---|---|---|"]
    for std in stds:
        d = slug(std["id"])
        rows.append(f"| {std['id']} | {d}/ | [README.md]({d}/README.md) |")
    name = GROUP_NAMES.get(group, group)
    write_block(MD_REF / group / "README.md", f"{name}の規格の原文と訳文",
                f"このディレクトリーには、群「{name}」（standards.tsv の group の値 {group}）の規格のディレクトリーを置く。"
                f"規格のディレクトリーには、原文のユニットと訳文を置く。原文のユニットは、購入した本文から取り出した（決定 64）。", rows,
                [("WAISO-JP の内容の一覧", "../README.md", "群と規格のディレクトリーと、購入した本文のユニットの置き方")])


def write_all(units, standards):
    """購入した本文の全てのユニットを書く。standards は {規格の ID: standards.tsv の行}。"""
    by_std = OrderedDict()
    for u in units:
        by_std.setdefault(u.standard, []).append(u)
    groups = OrderedDict()
    for sid, us in by_std.items():
        std = standards[sid]
        write_standard(std, us)
        groups.setdefault(std["group"], []).append(std)
    for group, stds in groups.items():
        write_group(group, stds)
    return {sid: len(us) for sid, us in by_std.items()}
