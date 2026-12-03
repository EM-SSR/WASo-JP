# gui

WASo-JP harness の管理 GUI に追加するビューである。パッケージごとのディレクトリーに分ける。サーバーは /harness/{パッケージの NAME}/ の下で各ディレクトリーを出し、管理 GUI は各ディレクトリーの views.js を読み込む。色と文字の大きさは、管理 GUI の style.css のクラスを使う。

| パス | パッケージ | ビュー |
|---|---|---|
| waiso/ | waiso | 「規格」 |
| auth/ | waiso_auth | 「プロファイル」「所見」「評定」「規則」「承認リクエスト」「依存の木」 |
| design/ | waiso_for_design | 「やり直し」 |
| management/ | waiso_for_management | 「テーラリングの表」「タスクの計画」 |
| math/ | waiso_for_math | 「定理の文」 |

工程と成果物は、WASo-organize-harness の「工程」のビューで、モデル waiso を選んで見る。
