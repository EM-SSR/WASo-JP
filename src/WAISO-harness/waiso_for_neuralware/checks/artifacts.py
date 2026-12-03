"""成果物の形を見る検査。nw-format と nw-items（neuralware/artifact-checks.md）。"""
import re

from waiso_auth.checks import MissingData, finding
from waiso_for_neuralware import runner
from waiso_for_software.components import header

ITEMS = {
    "モデルカード": {f"MC-{i}": n for i, n in enumerate(
        ("モデルの詳細", "意図した用途", "要因", "指標", "評価データ", "訓練データ", "定量的な分析", "倫理的な考慮", "注意と推奨"), 1)},
    "データの記録": {f"DS-{i}": n for i, n in enumerate(
        ("動機", "構成", "収集の過程", "前処理とクリーニングとラベル付け", "用途", "配布", "保守"), 1)},
    "影響評価": {f"IA-6.{i}": n for i, n in enumerate(
        ("範囲", "AI システムの情報", "データの情報と品質", "アルゴリズムとモデルの情報", "配備の環境", "関係者", "影響",
         "害と便益への対策"), 2)},
    "レッドチーミングの報告書": {f"RT-{i}": n for i, n in enumerate(
        ("背景と目的", "要約", "体制", "日程", "概要", "結果", "改善策の候補", "その他"), 1)},
    "モデルの評価の報告書": {f"EV-{i}": n for i, n in enumerate(
        ("検証と試験の手順", "使ったデータ", "精度と頑健性の指標", "試験のログ", "日付と責任者の署名を付けた試験の報告書"), 1)},
}
# 技術ドキュメントの項目は、YAML の欄 ai_act の値で選ぶ
AI_ACT = {
    "high-risk": {f"IV-{i}": n for i, n in enumerate(
        ("概要", "要素と開発の過程", "監視と制御", "性能指標の妥当性", "リスク管理", "変更", "適用した整合規格", "適合宣言の写し",
         "市販後の監視"), 1)},
    "gpai": {"XI-1": "概要", "XI-2": "要素と開発の過程"},
    "gpai-systemic": {"XI-1": "概要", "XI-2": "要素と開発の過程", "XI-3": "評価の戦略と結果", "XI-4": "敵対的な試験"},
}
FIELDS = {"モデルカード": ("license", "model-index")}
HAI_VALUES = ("適用", "違反", "対象外")
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*$", re.MULTILINE)


def nw_format(file, params):
    result = runner.run("formats", file)
    if result["error"] is None:
        return []
    return [dict(finding("nw-format", file, f"{file.name} の形式の誤り：{result['error']}", str(file), "format-error"),
                 value=result["kind"])]


def sections(text):
    """見出しの文 → その節の本文（次の同じか上の水準の見出しまで）。"""
    body = re.sub(r"^\ufeff?---\n.*?\n---\n", "", text, count=1, flags=re.DOTALL)
    marks = list(HEADING.finditer(body))
    out = {}
    for k, m in enumerate(marks):
        level = len(m.group(1))
        end = next((n.start() for n in marks[k + 1:] if len(n.group(1)) <= level), len(body))
        out[m.group(2)] = body[m.end():end].strip()
    return out


def required(head, kinds):
    """成果物の型の項目の集合 I(y) の和。技術ドキュメントは ai_act で選ぶ。"""
    out = {}
    for kind in kinds:
        out.update(ITEMS.get(kind, {}))
        if kind == "技術ドキュメント":
            if head.get("ai_act") not in AI_ACT:
                raise MissingData("欄 ai_act がないので、技術ドキュメントの項目の集合を選べない。")
            out.update(AI_ACT[head["ai_act"]])
    return out


def nw_items(file, params):
    head = header(file)
    kinds = {t.strip() for t in str(head.get("type", "")).split("、")}
    if params.get("type"):
        # 規則が型ごとにあるので、規則の型の項目だけを見る。型を 2 個書いた成果物で、同じ指摘が 2 個の規則に出ないようにする
        kinds &= {params["type"]}
    written = head.get("items") or {}
    found = sections(file.read_text(encoding="utf-8"))
    rows = []
    for item, name in required(head, kinds).items():
        heading = written.get(item)
        if heading is None:
            rows.append(dict(finding("nw-items", file, f"項目 {item}（{name}）がない", item, "missing-item"), value=name))
        elif heading not in found:
            rows.append(dict(finding("nw-items", file, f"見出し {heading} が本文にない", item, "missing-heading"), value=heading))
        elif not found[heading]:
            rows.append(dict(finding("nw-items", file, f"節 {heading} に本文がない", item, "empty-section"), value=heading))
    for kind in kinds:
        rows += [dict(finding("nw-items", file, f"欄 {k} がない", k, "missing-field"), value="")
                 for k in FIELDS.get(kind, ()) if k not in head]
    if head.get("interactive") is True:
        hai = head.get("hai") or {}
        rows += [dict(finding("nw-items", file, f"指針 G{i} の値 {hai.get(f'G{i}')} は 3 個の値のどれでもない", f"G{i}",
                              "guideline-value"), value=str(hai.get(f"G{i}")))
                 for i in range(1, 19) if hai.get(f"G{i}") not in HAI_VALUES]
    return rows
