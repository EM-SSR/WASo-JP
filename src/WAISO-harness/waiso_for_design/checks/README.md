# checks

Design の 8 個の検査である。式は docs/waiso-auth/design/checks.md にある。規則の表の「検査」の列が、次の名前を指す。

| 検査 | モジュール | 成果物の型 | 規則のパラメーター |
|---|---|---|---|
| contrast | contrast.py | トークン、スタイルシート、画面、ベクター画像、ラスター画像 | thresholds：用途（text、large-text、non-text）→ しきい値 |
| spacing、target | layout.py | 画面、スタイルシート | なし |
| color-difference | color_difference.py | トークン | なし。しきい値はトークンのファイルが書く（決定 42） |
| loudness、true-peak | audio.py | 音声 | target、tolerance、max（既定は EBU R 128 の −23.0、1.0、−1.0） |
| tokens-syntax | tokens_syntax.py | トークン | なし |
| report-items | report_items.py | 評価の報告書 | なし |

指摘の行は、区分 z（違反、人の確認、情報不足）を持つ。z を持たない行は違反である。waiso_auth.verify は、行の z をそのまま所見の判定の値にする。

画面とスタイルシートの検査は、評価の報告書の欄 screens のビューポートごとに Chromium で開く。同じファイルとビューポートの結果は、pages.py が 3 個の検査で使い回す。
