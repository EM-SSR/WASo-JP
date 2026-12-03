# WAISO-harness

規格に沿って成果物を審査するハーネスである。WASo-JP harness の管理システム（サーバー、$\Sigma$、フック、管理 GUI、エディター）を共有する。設計は docs/waiso-auth/ に、規格のデータの設計は docs/waiso/ にある。

## パッケージと依存の木

依存は木である（docs/waiso-auth/formalization/tree.md）。矢印は、左のプロファイルが右のプロファイルを親に持つことを表す。親の検査、型、規則は、子の分野の審査にも適用される。全てのプロファイルは waiso_auth を読み込み、waiso_auth は waiso を読み込む。

```mermaid
flowchart LR
  pcb["waiso_for_pcb"] --> docs["waiso_for_docs"]
  cad["waiso_for_cad"] --> docs
  design["waiso_for_design"] --> docs
  software["waiso_for_software"] --> docs
  management["waiso_for_management"] --> docs
  neuralware["waiso_for_neuralware"] --> software
  math["waiso_for_math"] --> software
```

| パス | 内容 |
|---|---|
| waiso/ | 規格のデータ。規格の一覧、規則の表、用語集の英語と訳語の対の読み込み |
| waiso_auth/ | 分野によらない審査。規則の承認、検査の呼出し、取り消せない操作の承認、工程の表の登録 |
| waiso_for_docs/ | ドキュメント（Docs）のプロファイル。依存の木の根である |
| waiso_for_pcb/ | プリント基板（PCB）のプロファイル。KiCad の検査と、PCB の工程の表 |
| waiso_for_cad/ | 機械（CAD、CAE）のプロファイル。STEP、形状、解析の報告書の検査と、CAD の工程の表 |
| waiso_for_design/ | デザイン（Design）のプロファイル |
| waiso_for_software/ | ソフトウェア（SW）のプロファイル。言語のアダプターと検査 |
| waiso_for_neuralware/ | ニューラルウェア（NW）のプロファイル |
| waiso_for_management/ | マネジメント（MG）のプロファイル。計画の検査、テーラリングの表、タスクの記録 |
| waiso_for_math/ | 数学（Math）のプロファイル |
| criticality.qmd | このハーネスの Docs、MG、Math のパッケージの重要度の分類の記録（決定 67） |
| gui/ | 管理 GUI に追加するビュー。パッケージごとのディレクトリーに分ける |
| tests/ | 検査と審査の流れの試験と、その例のファイル |
| data/ | 規格の一覧と、外部のツールを探すディレクトリー |

society/plugins.py は、tree.md「読み込みの順序」の 11 個の順に読み込む。プロファイルは init で、検査と工程の表を waiso_auth に登録する。

## 必要なもの

WASo-JP harness の README.md が挙げるツールのほか、次のものを使う。

| ツール | 使い道 |
|---|---|
| KiCad（9.0 か 10.0） | kicad-cli で ERC と DRC を実行する |
| SKiDL | Python で回路図とネットリストを書く |
| Quarto 1.11.9 | 和訳と設計書の qmd を HTML に描画する |

外部のツールは、環境変数、PATH、data/tools.json の roots の順に探す（waiso_auth/tools.py）。KiCad の環境変数は KICAD_CLI である。

## 使い方

管理システムのサーバーが起動するとき、society/plugins.py がこのハーネスを読み込む。MCP のツールは `waiso_` で始まる。
