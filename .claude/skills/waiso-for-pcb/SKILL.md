---
name: waiso-for-pcb
description: プリント基板（PCB）の電子回路を規格に沿って設計し、認証官に出す前に審査する。SKiDL の Python で回路を書き、KiCad で回路図と基板を作るときに使う。回路図を、ERC（電気的な規則の検査）で審査するときにも使う。基板を、DRC（設計規則の検査）と導体の検査で審査するときにも使う。ネットリストを、参照指定の検査で審査するときにも使う。PCB の工程の表で、工程のレビュー（システム要求レビュー SRR から運用準備レビュー ORR まで）に出す成果物を準備するときにも使う。製造のデータを出力する前にも使う。審査の共通の手順はスキル waiso-auth に、規格のデータはスキル waiso にある。
---

# waiso-for-pcb でプリント基板を設計し、審査する手順

waiso-for-pcb は、プリント基板（PCB）のプロファイルである。waiso-for-pcb は、waiso-auth に PCB の検査と工程の表を追加する。

スキル waiso-auth には、次の手順がある。

- 成果物の型の決定の方法
- 判定の値
- 所見の分類と扱い
- 提出の条件
- レビューを通る条件

規格の一覧、和訳、用語集、規則の表を読む手順は、スキル waiso にある。

パスは全て、WASo-JP のリポジトリーのルートからの相対パスである。設計の理由は、次のファイルにある。

- docs/waiso-auth/pcb/formalization.md：PCB のプロファイルの規格、成果物の型、検査、工程の表、しきい値の既定の値
- docs/waiso-auth/pcb/process.md：PCB の工程と成果物の表
- docs/waiso/formalization.md の「強いルールのテスト」：検査の種類と規格

実装は src/WAISO-harness/waiso_for_pcb にある。サブエージェントは、src/WAISO-harness のファイルを変えない。

## 略語

| 略語 | 元の用語 |
|---|---|
| ERC | 電気的な規則の検査（Electrical Rules Check） |
| DRC | 設計規則の検査（Design Rules Check） |
| KLC | KiCad のライブラリーの規約（KiCad Library Conventions） |
| IPC | 電子回路の基板と組立ての規格を出す業界団体。IPC-2221 などの規格の名前に付く |
| IEC | 国際電気標準会議（International Electrotechnical Commission） |

## 使うツール

| ツール | 使い道 |
|---|---|
| KiCad（9.0 か 10.0） | kicad-cli で ERC と DRC を実行する。D:\Programs\KiCAD にある |
| SKiDL | Python で回路図とネットリストを書く |
| Quarto 1.11.9 | 設計のドキュメントと要求仕様の qmd を HTML に描画する |

管理システムは、kicad-cli を環境変数 KICAD_CLI、PATH、src/WAISO-harness/data/tools.json の roots の順に探す。

## 設計

1. 回路を SKiDL の Python で書く。Python を実行して、KiCad の回路図（.kicad_sch）とネットリスト（.net）を作る。
2. 基板（.kicad_pcb）を KiCad で作る。
3. 設計のドキュメントと要求仕様を qmd で書く。YAML のヘッダーに、type（ドキュメントか要求仕様）と、ISO 7200 のデータフィールドを書く。Quarto で HTML に描画する。

## 成果物の型

PCB の成果物の型は、次のとおりである。管理システムは、拡張子で型を決定する。

| 拡張子 | 型 |
|---|---|
| .kicad_sch | 回路図 |
| .net | ネットリスト |
| .kicad_pcb | 基板 |

PCB の型には、ほかに「部品表」と「製造データ」がある。「製造データ」は、製造のデータを表す型の名前である。ただし、2026-11-24 の時点で、この二つの拡張子の登録と、この二つを対象にする検査はない。

## 検査

1. `waiso_check(path, target)` を呼ぶ。path は、リポジトリーのルートからの相対パスである。target は、拡張子で型が決定されないときに使う型である。
2. 結果の所見を、スキル waiso-auth の「審査」の手順で読み、修正する。

PCB の検査は、次の表のとおりである（src/WAISO-harness/waiso_for_pcb/checks/README.md）。規則の表の「検査」の列が、この名前を指す。

| 検査 | 対象 | パラメーター | kind |
|---|---|---|---|
| erc | 回路図（.kicad_sch） | exclude：除外する違反の種類と理由 | kicad-cli の違反の種類（例：power_pin_not_driven） |
| drc | 基板（.kicad_pcb） | rules：ネットクラスごとの値、exclude | kicad-cli の違反の種類 |
| conductor | ネットクラスの表 | netclasses：電流、許す温度上昇、銅の厚さ（oz）、層 | parameter |
| refdes | ネットリスト（.net） | classes：IEC 81346-2 のクラスのコードの一覧 | format、duplicate、class |

分野によらない検査（titleblock、doctype、requirement）は、src/WAISO-harness/waiso_auth/checks/README.md にある。

検査の規則は、次のとおりである。

- 除外には、必ず理由を書く。理由のない除外は、検査が受け付けない。
- erc と drc は、設計のディレクトリーの KiCad のファイルを一時的なディレクトリーに写して実行する。元のファイルは変わらない。
- drc の rules の値は、設計者の .kicad_dru の規則の後ろに追加される。基板と同じ名前の回路図があれば、回路図との照合の違反（schematic_parity）も出る。
- conductor は、ネットクラスの値が欠けていないかを確認する。導体の幅そのものは、drc が判定する。

ランドパターンのしきい値の既定の値は、KLC の値である。導体のしきい値の既定の値は、IPC-2221 と IPC-2152 の表と式から求める。

## 工程

1. `waso_organize_plan(root, model="waiso")` で、プロジェクトを PCB の工程の表に登録する。
2. docs/waiso-auth/pcb/process.md の「成果物の表」で、各成果物を出すレビューと、求める成熟度を読む。
3. 成果物の状態を、スキル waiso-auth の「工程とレビュー」の手順で進める。

成果物の表は、次の 18 行からなる。

| 記号 | 成果物 |
|---|---|
| SYRS | 要求仕様 |
| SDP | 開発の計画 |
| REVP | レビューの計画 |
| VERP | 検証の計画 |
| ARCH | システムの構造と参照指定の表 |
| SCH | 回路図（SKiDL の Python と、そこから作る KiCad の回路図） |
| BOM | 部品表 |
| LAND | ランドパターンの選定 |
| PCB | 基板の設計データ |
| ERC | ERC と DRC の結果の記録 |
| FAB | 製造のデータ（ガーバー、ドリル、部品表、実装の座標） |
| ASM | 組立てと受入れの基準の記録 |
| VERR | 検証の報告 |
| ACCP | 受入れの計画 |
| USRD | 取扱説明書 |
| MNTP | 保守の計画 |
| DOCL | ドキュメントの一覧 |
| HDR | 各ドキュメントのヘッダー |

手順の番号の条件は、CAD の解析の報告書だけに付く。そのため、PCB では、レビューを通る条件の $\nu(\delta, k)$ は、全ての成果物で 0 である。

## 製造のデータの出力

製造のデータ（FAB）の出力は、取り消せない操作である。

1. `waiso_request(kind, target, reason)` で、人間に承認を依頼する。
2. 人間が、管理 GUI の「承認リクエスト」のビューで決定するまで、出力を開始しない。
