"""規則の表 Q° を読む。表は docs/waiso/rules/ の直下とサブディレクトリーの *.md にあり、サブエージェントが書いてエディターがレビューする。

承認の状態 σ_q は waiso_auth が持つ。このモジュールは表の行だけを返す。
"""
from waiso import REPO

RULES_DIR = REPO / "docs" / "waiso" / "rules"
# 検査は、範囲が S の規則を実装する検査の名前である。ほかの範囲の規則は「—」にする。
HEAD = ["ID", "規格", "箇条", "水準", "範囲", "対象", "検査", "規則", "パラメーター"]
# 判定者は P（プログラム）、L（LLM）、H（人間）。分野は 0（全ての分野）か PCB、CAD。重大は 1 か 0。
# 件数は、軽微な不適合を重大に上げる件数 n_q で、「なし」は上げないことを表す。
# 表の見出しの「テスト」の列は、行の値では「検査」のキーで持つ。前の版の表の見出し「検査」も読む。
HEAD_TEST = [("テスト" if c == "検査" else c) for c in HEAD]
EXTRA = ["判定者", "分野", "重大", "件数"]
LEVELS = ("知識", "無料", "本文")


def defaults(row):
    """4 列のない表（WAISO の版 1）の行の値。判定者は範囲から決まる（formalization/review.md「判定者」）。"""
    return {"判定者": "P" if row["範囲"] == "S" else "L", "分野": "0", "重大": "0", "件数": "なし"}


def parse(path, name=None):
    """name は、表のディレクトリーからの相対パス。省くと、ファイルの名前にする。"""
    out, cols = [], None
    for line in path.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.startswith("|") else None
        if cells in (HEAD, HEAD + EXTRA, HEAD_TEST, HEAD_TEST + EXTRA):
            cols = [("検査" if c == "テスト" else c) for c in cells]
        elif cols and cells and not set(line) <= set("|-: "):
            row = dict(zip(cols, cells))
            out.append({**defaults(row), **row, "file": name or path.name, "columns": cols})
        elif cols and cells is None:
            cols = None
    return out


def rows(rules_dir=RULES_DIR):
    """直下とサブディレクトリーの表。直下の要素を 32 個までにするため（規則 D-2）、分野の表はサブディレクトリーに置ける。"""
    files = sorted(p for p in rules_dir.rglob("*.md") if p.name != "README.md")
    return [r for p in files for r in parse(p, p.relative_to(rules_dir).as_posix())]
