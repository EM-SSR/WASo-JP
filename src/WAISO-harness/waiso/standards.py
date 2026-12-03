"""規格の一覧 S（data/standards.tsv）と、規格ごとの原文の有無。"""
import csv
from functools import lru_cache

from waiso import DATA, SOURCES

GROUPS = {"document": "ドキュメントと工程", "electrotechnical": "電気技術のドキュメント", "pcb": "プリント基板と組立て",
          "drawing": "機械製図", "gps": "製品の幾何特性仕様（GPS）", "product-data": "製品データ（STEP）",
          "simulation": "解析の検証と妥当性確認",
          "ergonomics": "人間工学", "color": "測色と色差", "symbols": "安全標識と図記号", "accessibility": "アクセシビリティー",
          "audio": "音とラウドネス", "web": "Web のアクセシビリティー",
          "ai-concepts": "AI の概念と工程", "ai-evaluation": "AI の性能と頑健性の評価", "ai-frameworks": "AI の国と地域の枠組み",
          "ai-management": "AI の管理とリスク", "ai-models": "言語以外のモデルと AI の計算", "ai-quality": "AI とデータの品質",
          "sw-process": "ソフトウェアの工程", "sw-design": "設計の記述", "sw-testing": "ソフトウェアの試験",
          "sw-quality": "ソフトウェアの品質", "sw-review": "レビュー", "sw-documentation": "ユーザーのドキュメントと計画",
          "sw-vocabulary": "ソフトウェアの語彙",
          "docs-writing": "文の書き方", "docs-formats": "ドキュメントの形式", "docs-information-for-users": "利用者の情報",
          "docs-references": "参照と書誌", "docs-terminology": "用語の作業",
          "mg-planning": "技術の計画", "mg-schedule-cost": "日程とコスト", "mg-project": "プロジェクトマネジメント",
          "mg-risk": "リスク", "mg-innovation": "イノベーション", "mg-asset": "アセットマネジメント",
          "math-quantities": "量と記号", "math-numerics": "数値の計算", "math-statistics": "統計",
          "math-uncertainty": "測定の不確かさ", "math-formal-specification": "形式仕様と文法",
          "math-markup": "数式のマークアップ", "math-notation": "数学の関数と記法"}
# 群の分野。0 は全ての分野で共有する規格である（docs/waiso-auth/decisions.md の決定 15）。
DOMAIN = {"document": "0", "electrotechnical": "PCB", "pcb": "PCB", "drawing": "CAD", "gps": "CAD",
          "product-data": "CAD", "simulation": "CAD",
          "ergonomics": "Design", "color": "Design", "symbols": "Design", "accessibility": "Design", "audio": "Design",
          "web": "Design",
          "ai-concepts": "NW", "ai-evaluation": "NW", "ai-frameworks": "NW", "ai-management": "NW", "ai-models": "NW",
          "ai-quality": "NW",
          "sw-process": "SW", "sw-design": "SW", "sw-testing": "SW", "sw-quality": "SW", "sw-review": "SW",
          "sw-documentation": "SW", "sw-vocabulary": "SW",
          **{g: "Docs" for g in ("docs-writing", "docs-formats", "docs-information-for-users", "docs-references",
                                 "docs-terminology")},
          **{g: "MG" for g in ("mg-planning", "mg-schedule-cost", "mg-project", "mg-risk", "mg-innovation", "mg-asset")},
          **{g: "Math" for g in ("math-quantities", "math-numerics", "math-statistics", "math-uncertainty",
                                 "math-formal-specification", "math-markup", "math-notation")}}


@lru_cache
def table():
    with open(DATA / "standards.tsv", encoding="utf-8", newline="") as f:
        return tuple(csv.DictReader(f, delimiter="\t"))


def get(sid):
    return next((s for s in table() if s["id"] == sid), None)


def sources(s):
    """無料で入手した原文のうち、ファイル名に規格の番号を含むもの。

    番号がほかの規格のファイル名にも含まれるとき（ASME V&V 20 の 20 など）は、sources の列に glob の形を書く。
    """
    if "*" in s["sources"]:
        return sorted(p.name for p in SOURCES.glob(s["sources"]) if p.is_file())
    number = s["id"].split()[-1].split("-", 1)[-1].lower() if s["publisher"] == "IPC" else s["id"].split()[-1]
    folder = SOURCES / s["sources"]
    return sorted(p.name for p in folder.glob("*") if p.is_file() and number.lower() in p.name.lower())


def text():
    lines = ["| 規格 | 群 | 版 | JIS | 無料の原文 |", "|---|---|---|---|---|"]
    for s in table():
        jis = f"{s['jis']}（{s['jis_relation']}）" if s["jis"] else "なし"
        lines.append(f"| {s['id']} | {GROUPS[s['group']]} | {s['edition']} | {jis} | {len(sources(s))} 個 |")
    return "\n".join(lines)
