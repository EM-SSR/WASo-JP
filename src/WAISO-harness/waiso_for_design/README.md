# waiso_for_design

デザインのプロファイル $\Pi_{\text{Design}}$ の Python のパッケージである。waiso_auth だけを読み込む。式は docs/waiso-auth/design/ の formalization.md と checks.md にある。

| パス | 中身 |
|---|---|
| \_\_init\_\_.py | 分野の名前 Design、工程の表のパス |
| color.py | WCAG 2.2 の相対輝度とコントラスト比。sRGB の色だけを計算する |
| tokens.py | DTCG の形式のトークンの読み取り。型と参照の解決 |
| reports.py | 検査が読む評価の報告書 $R(\delta)$ と、検査の結果の記録（CHK） |
| pages.py | 画面と SVG を Chromium で開いた結果の共有と、スタイルシートを読む画面の探索 |
| runner.py | jobs/ のスクリプトを uv の環境で走らせる。axe-core の場所を探す |
| jobs/ | 外部のライブラリーを使うスクリプト。中身は jobs/README.md |
| checks/ | 8 個の検査と、成果物の型の登録。中身は checks/README.md |
| rework.py | 評価の結果で ISO 9241-210 の活動に戻ったときのやり直し $\mathrm{redo}(p)$（決定 39） |
| plugin.py | 管理システムへのつなぎ。API の activities と redo |

## 外部のツール

| ツール | 版 | 保存先 |
|---|---|---|
| colour-science、soundfile、pyebur128、Pillow、Playwright | checks.md「ツール」の版 | uv のキャッシュ。runner.py の PINS で版を固定する |
| Chromium | Playwright 1.65.2 が入れる版 | Playwright の既定の場所（%LOCALAPPDATA%\ms-playwright）。`uv run --with playwright==1.65.2 python -m playwright install chromium` で入れる |
| axe-core | 4.14.1 | npm の既定のキャッシュ。`npm exec --package=axe-core@4.14.1` が初回に取得する |

## やり直しの API

POST /api/waiso-for-design/redo に {"root": プロジェクトのルート, "activity": 活動} を送ると、$\mathrm{redo}(p)$ のレビューで最初に出す承認済みの成果物を「要更新」に戻す。活動は 7.2、7.3、7.4 構想、7.4 具体化、7.5 のどれかである。結果の reopened は、戻した成果物の記号の列である。
