# WASo-organize-harness

プロジェクトの構造（工程、成果物、ディレクトリー、ファイル、コメント、識別子）を、出典を持つ番号付きの規則で検査するハーネスである。WASo-JP harness と、管理システムのサーバー、状態 Σ、フック、管理 GUI を共有する。設計は docs/organize/ にある。

## 仕組み

```mermaid
flowchart LR
  SV[WASo-JP harness のサーバー] -- society/plugins.py --> PL[organize/plugin.py]
  PL --> SC[検査<br/>scan、tree、lang_*、naming]
  PL --> PN[工程と成果物<br/>plan]
  PN --- DB[(Σ の org_* の表)]
  GUI[管理 GUI] -- /api/organize --> SV
  GUI -- /harness/organize/views.js --> SV
```

| 足すもの | 中身 |
|---|---|
| MCP のツール | `waso_organize_scan`、`waso_organize_plan`、`waso_organize_deliverable`、`waso_organize_state` |
| フック | Edit と Write の後に、書いたファイルとそのディレクトリーの指摘を `additionalContext` で渡す |
| エディターの本文 | rules.md の範囲 W'、N、F の規則を、WASo-JP のエディターのルールに足す |
| 管理 GUI | 「構造」と「工程」のタブ |

## ディレクトリー

| パス | 中身 |
|---|---|
| organize/ | Python のパッケージ。分け方は organize/README.md |
| data/ | 工程と成果物の表、検査から外すパス |
| gui/ | 管理 GUI に足すビュー |

## 使い方

- 管理システムを通すときは、WASo-JP harness の README.md のとおりにサーバーを起動する。このハーネスは、サーバーが起動するときに読み込まれる。
- 端末で検査するときは、WASo-JP のディレクトリーで次を実行する。指摘があると終了コードは 1 である。

```bash
PYTHONPATH=src/WASo-organize-harness python -m organize scan src
```
