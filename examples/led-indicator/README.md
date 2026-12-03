# ケーススタディー：LED の表示灯の設計

このファイルは、WAISO のケーススタディーの説明である。このケーススタディーでは、エージェントが、表示灯の基板を WAISO の手順で設計し、工程を SRR から CDR まで進める。表示灯は、5 V の直流を入力すると、緑の LED を 1 個光らせる。目的は、WAISO のハーネス（エージェントに作業の手順と道具を与える仕組み）で、工程を最後まで動かせるかを確かめることである。

このファイルのパスのうち、docs/waiso/、.claude/、tools/ で始まるものは、WASo-JP のリポジトリーのルートからの相対パスである。ほかのパスは、examples/led-indicator/ からの相対パスである。

基板の部品は次の 3 個である。参照指定は、IEC 81346-2 のクラスのコードで付けた。

| 参照指定 | 部品 | 役割 |
|---|---|---|
| XD1 | 2 ピンのピンヘッダー | 5 V の直流の入力 |
| RA1 | 抵抗器 | LED の電流を制限する |
| PF1 | 緑の LED | 光って通電を示す |

部品の値と、値を出した式は、要求仕様（docs/syrs.qmd）の「9.5.19.2 部品の値の求め方」の節にある。参照指定のクラスのコードは、システムの構造と参照指定の表（docs/arch.qmd）にある。LED の参照指定は、SRR では PG1 であったが、PDR で PF1 に変えた。

このファイルで使う略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| LED | 発光ダイオード（Light Emitting Diode） |
| ISO、IEC | 国際標準化機構（International Organization for Standardization）、国際電気標準会議（International Electrotechnical Commission） |
| SRR、PDR、CDR | システム要求レビュー（System Requirements Review）、基本設計レビュー（Preliminary Design Review）、詳細設計レビュー（Critical Design Review） |
| WAISO | 電子回路を規格に沿って設計するハーネスの名前（docs/waiso/README.md） |
| YAML | データを書く形式の名前（YAML Ain't Markup Language） |
| qmd | Quarto で描画する Markdown のファイル（Quarto Markdown） |
| HTML | ウェブページを書く言語（HyperText Markup Language） |
| GUI | 画面で操作するユーザーインターフェース（Graphical User Interface）。管理 GUI は、WAISO の管理システムの画面を指す |
| SYRS、SDP、REVP、VERP、VERR、DOCL、HDR、ARCH、SCH、BOM、LAND、PCB、ERC、FAB、ASM、USRD | 成果物の記号。docs/waiso-auth/pcb/process.md の成果物の表で定めた |
| ERC、DRC | 電気的な規則の検査（Electrical Rules Check）、設計規則の検査（Design Rules Check）。ERC は成果物の記号にも使う |

## ディレクトリーの中身

今置いているのは、CDR に出す成果物である。qmd のファイルの名前は、成果物の記号を小文字にしたものである。成果物の記号と、各レビューで求める成熟度は、docs/waiso-auth/pcb/process.md の成果物の表にある。

| パス | 成果物 | CDR で求める成熟度 |
|---|---|---|
| README.md | このファイル。プロジェクトの目的と手順 | — |
| docs/syrs.qmd | SYRS：要求仕様 | Updated |
| docs/sdp.qmd | SDP：開発の計画 | Updated |
| docs/revp.qmd | REVP：レビューの計画 | Updated（PDR で承認した版のまま） |
| docs/verp.qmd | VERP：検証の計画 | Updated |
| docs/verr.qmd | VERR：検証の報告 | Preliminary |
| docs/docl.qmd | DOCL：ドキュメントの一覧と、HDR：各ドキュメントのヘッダーの一覧 | Updated |
| docs/arch.qmd | ARCH：システムの構造と参照指定の表 | Updated |
| circuit/led_indicator.py、kicad/led-indicator.kicad_sch、kicad/led-indicator.net | SCH：回路を書いた SKiDL の Python と、KiCad 9 の回路図とネットリスト | Baseline |
| docs/bom.qmd | BOM：部品表 | Baseline |
| docs/land.qmd | LAND：ランドパターンの選定 | Baseline |
| circuit/led_indicator_pcb.py、kicad/led-indicator.kicad_pcb、kicad/led-indicator.kicad_pro | PCB：基板の設計データを作る Python と、KiCad 9 の基板とネットクラス | Baseline |
| docs/erc-cdr.qmd | ERC：ERC と DRC の結果の記録（CDR） | Baseline |
| docs/erc-pdr.qmd | ERC：ERC と DRC の結果の記録（PDR）。前の版で、変えない | — |
| docs/fab.qmd | FAB：製造のデータ（製造の指示と、書き出しの計画） | Preliminary |
| docs/asm.qmd | ASM：組立てと受入れの基準の記録 | Preliminary |
| docs/usrd.qmd | USRD：取扱説明書 | Preliminary |
| docs/records/ | DOCL、HDR の前の版（SRR の版 A と PDR の版 B） | — |
| docs/README.md、circuit/README.md、kicad/README.md、docs/records/README.md | 各ディレクトリーのファイルの一覧 | — |

各 qmd の先頭にある YAML のヘッダーには、ISO 7200 のデータフィールドを書いた（規則 WD-1、WD-5〜WD-7）。このヘッダーが、成果物 HDR に当たる。

## 製造のデータの書き出し

製造のデータは、まだ書き出していない。製造のデータは、次のファイルから成る。

- ガーバー
- ドリル
- 部品表
- 実装の座標
- 電気試験のネットリスト

書き出しは取り消せない操作で、人間の承認が要る（docs/waiso/decisions.md の決定 11）。CDR では、書き出しの計画だけを docs/fab.qmd に書いた。書き出しの命令と出力の場所（fab/）は、docs/fab.qmd の「書き出しの計画」の節にある。fab/ は、人間が管理 GUI で書き出しを承認した後に作る。

## 使う手順

手順は、.claude/skills/waiso/SKILL.md の工程に従う。

1. `waso_organize_plan(root="examples/led-indicator", model="waiso")` で、このプロジェクトを工程の表に登録する。
2. 成果物を書き、`waso_organize_deliverable` で状態を「作成中」にする。traces には、その成果物の基になるファイルを渡す。
3. `waiso_check(path, target)` で検査する。docs/syrs.qmd は target を「要求仕様」に、各 qmd は target を「ドキュメント」にする。回路図、ネットリスト、基板は、target をそれぞれ「回路図」「ネットリスト」「基板」にする。
4. `python tools/check/lint.py` で、書いたファイルを確かめる。
5. `waso_review(kind="document", ...)` でレビューを受け、レビューが「完了」か「確認待ち」になったら、状態を「レビュー中」にする。
6. メインエージェントが成果物を承認する。各レビューを通る条件は、そのレビューに出す全ての成果物が、次のどちらかであることである（docs/revp.qmd の判定の式）。
   - 承認されていて、承認したときの成熟度が、求める成熟度以上である。
   - 除外されている。

回路図、ネットリスト、基板は、次の順に作る。KICAD9_SYMBOL_DIR には、KiCad 9 の symbols のディレクトリーを入れる。

```
cd examples/led-indicator
KICAD9_SYMBOL_DIR="C:/Program Files/KiCad/9.0/share/kicad/symbols" python circuit/led_indicator.py
"C:/Program Files/KiCad/9.0/bin/python.exe" -X utf8 circuit/led_indicator_pcb.py
```

qmd は、Quarto で HTML に描画できる。

```
quarto render examples/led-indicator/docs
```
