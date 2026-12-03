# management

waiso_for_management の管理 GUI のビューである。API は /api/waiso-for-management/ の下にある。

| ファイル | 内容 |
|---|---|
| views.js | 管理 GUI に渡すビューの一覧 |
| tailoring.js | 「テーラリングの表」のビュー。成果物の行とレビューの列のセルで、テーラリングの表の値 $x(\delta, k)$ を変える。要求を適用しないときは理由を必ず書く |
| plan.js | 「タスクの計画」のビュー。TPL の作業ごとの最も早い開始と終了の時刻、総余裕と、TPL のテスト結果を示す |
