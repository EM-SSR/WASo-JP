# gui

WASo-JP harness の管理 GUI に足すビューである。サーバーは /harness/organize/ の下でこのディレクトリーを出し、管理 GUI は views.js を読み込む。

| ファイル | 中身 |
|---|---|
| views.js | 管理 GUI に渡すビューの一覧と、views.css の読込み |
| structure.js | 「構造」のビュー。強い規則の指摘をディレクトリーの木で表示する |
| process.js | 「工程」のビュー。レビューごとの列に成果物を並べ、状態を変える |
| views.css | 2つのビューの見た目。色と文字の大きさは管理 GUI の style.css のトークンを使う |
