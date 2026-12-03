# WASo-JP harness

WASo-JP のエージェントソサエティーを動かす管理システムである。設計の式は docs/society/formalization.md に、メインエージェントの手順は .claude/skills/waso-jp/SKILL.md にある。

## 仕組み

```mermaid
flowchart LR
  CC[Claude Code のセッション] -- フックのイベント --> HK[hooks/hook.py]
  CC -- MCP（stdio） --> RL[python -m society mcp]
  HK -- POST /hook --> SV[society/server.py]
  RL -- POST /mcp --> SV
  GUI[管理 GUI] -- /api --> SV
  SV --- DB[(.work/society/state.db)]
```

- Claude Code は、.claude/settings.json のフックと .mcp.json の MCP サーバーで、このシステムにつながる。
- MCP の中継（`python -m society mcp`）は、サーバーが動いていなければ起動する。
- サーバーは http://127.0.0.1:8765/ で、管理 GUI と API を出す。ほかのリポジトリーのサーバーが 8765 を使っているときは、空いたポートを選び、.work/society/port に書く（society/instance.py）。ポートは環境変数 `WASO_PORT` でも決められる。
- フックは、ソサエティーに登録したセッション（`waso_start` を呼んだセッション）で働く。サーバーに接続できないときは、終了コード 2 で止める。

## ディレクトリー

| パス | 内容 |
|---|---|
| society/ | サーバー。モジュールの分担は society/README.md |
| hooks/hook.py | 全てのフックのイベントを POST /hook へ渡す |
| hooks/user.py | ユーザー設定のフックが最初に呼ぶスクリプト。WASo-JP の外で始めたセッションのイベントを hook.py へ渡す |
| gui/ | 管理 GUI（素の HTML、CSS、JavaScript） |
| data/ | ルールの割当て、禁止の語、珍しさのしきい値、カナリア、人間に向けた文で使ってよいラテン文字の名前。一覧は data/README.md |
| models/ | KenLM の重み。取り方は models/README.md |
| tests/ | society のモジュールの試験。走らせ方は tests/README.md |

管理 GUI の分け方と画面の決め方は gui/README.md にある。

試験のときは、環境変数 `WASO_PORT` と `WASO_STATE_DIR` で、動いているサーバーと別のポートと Σ を使う。society のモジュールは、この 2 個の値を読み込みのときに決めず、呼ぶたびに読む。

## 必要なもの

- Python 3.12 以降と、`pip install ufal-kenlm==26.4.1 sentencepiece`
- Node.js と npx（tools/check/lint.py が textlint を呼ぶ）
- models/kenlm/ の重み

## 使い方

1. WASo-JP のディレクトリーで Claude Code のセッションを始める。.claude/settings.json のフックと .mcp.json の MCP サーバーが読み込まれる。
2. スキル waso-jp を呼ぶ。メインエージェントが `waso_start` を呼ぶと、ソサエティーの作業が始まる。
3. ブラウザーで、`waso_start` の結果にある管理 GUI の URL を開く。

ほかのディレクトリーで使うときは、ユーザー設定に同じものを登録する。

| 登録先 | 内容 |
|---|---|
| ~/.claude/skills/waso-jp、waso-organize | .claude/skills/ の同じ名前のディレクトリーへのジャンクション |
| ~/.claude/agents/waso | .claude/agents/ へのジャンクション |
| ~/.claude.json の mcpServers.waso | .mcp.json と同じ中継。PYTHONPATH は src/WASo-JP-harness の絶対パス |
| ~/.claude/settings.json の hooks | .claude/settings.json と同じ 8 種類のイベントで hooks/user.py を呼ぶ |

サーバーのログは .work/society/server.log に、状態は .work/society/state.db に残る。
