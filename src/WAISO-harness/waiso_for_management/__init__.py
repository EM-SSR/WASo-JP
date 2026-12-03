"""マネジメントのプロファイル Π_MG。親は Docs である（決定 53）。

式は docs/waiso-auth/management/ の formalization.md、checks.md、rules.md に、設計は design.md に従う。
工程の列は、ECSS-M-ST-10C の 4.4.3 の 13 個のレビュー Φ13 である（決定 55）。
"""
from waiso_auth import REPO

DOMAIN = "MG"
PARENT = "Docs"
REVIEWS = (("MDR", "ミッション定義レビュー"), ("PRR", "予備要求レビュー"), ("SRR", "システム要求レビュー"),
           ("PDR", "基本設計レビュー"), ("CDR", "詳細設計レビュー"), ("QR", "適格性確認レビュー"),
           ("AR", "受入れレビュー"), ("ORR", "運用準備レビュー"), ("FRR", "飛行準備レビュー"),
           ("LRR", "打ち上げ準備レビュー"), ("CRR", "試運転の結果のレビュー"), ("ELR", "運用終了レビュー"),
           ("MCR", "ミッション終了レビュー"))
# qmd の YAML の type で決まる型（formalization.md の成果物の表の「成果物」の列）
TYPES = ("ConOps", "SEMP", "PMP", "製品の木", "WBS", "WPD", "コストの見積りの報告", "リスク管理の方針",
         "リスク管理の計画", "リスク評価の報告", "SAMP", "レビューの決定の記録", "日程の進捗の報告",
         "コストと工数の報告", "プログラムのロードマップ")
SCHEDULE = "日程"
PLAN = "タスクの計画"
PROCESS_MD = REPO / "docs" / "waiso-auth" / "management" / "process.md"
MODEL = "waiso-management"
