# 報告：表示灯の基板を WAISO-Auth で審査した例

このファイルは、WAISO-Auth で審査する例を説明する。WAISO-Auth は、成果物を承認済みの規則で審査する仕組みである（.claude/skills/waiso-auth/SKILL.md）。この審査は、成果物を認証官へ出す前の段階で行う。この例では、エージェントが、表示灯の基板の成果物を WAISO-Auth で審査し、工程をシステム要求レビュー（SRR）から詳細設計レビュー（CDR）まで進める。表示灯は、5 V の直流を入力すると、緑の発光ダイオード（LED）を 1 個光らせる。

この例の目的は、プリント基板（PCB）の工程を SRR から CDR まで動かせるかを確かめることである。確かめるときは、WAISO-Auth の次の三つを使う。

- `waiso_check` が出す所見
- 提出の条件 submit
- レビューを通る条件 pass_PCB

結果は、次のとおりである。CDR までに成熟度を求める 16 行の成果物は、全て差戻しの所見を持たず、提出できる。注意の所見は 7 件で、全て人間が判定の値を決める所見である。16 行の成果物の状態は、「レビュー中」である。CDR を通るかは、人間が成果物を承認した後に決まる。

## パス、部品、略語

このファイルのパスのうち、次の文字列で始まるものは、WASo-JP のリポジトリーのルートからの相対パスである。

- docs/waiso/
- docs/waiso-auth/
- .claude/
- src/
- tools/
- examples/led-indicator/

ほかのパスは、examples/waiso-auth/pcb/ からの相対パスである。

基板の部品は次の 3 個である。参照指定は、IEC 81346-2 のクラスのコードで付けた。

| 参照指定 | 部品 | 役割 |
|---|---|---|
| XD1 | 2 ピンのピンヘッダー | 5 V の直流の入力 |
| RA1 | 抵抗器 | LED の電流を制限する |
| PF1 | 緑の LED | 光って通電を示す |

部品の値と、値を出した式は、要求仕様（docs/syrs.qmd）の「9.5.19.2 部品の値の求め方」の節にある。参照指定のクラスのコードは、システムの構造と参照指定の表（docs/arch.qmd）にある。

このファイルで使う略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| LED | 発光ダイオード（Light Emitting Diode） |
| PCB | プリント基板（Printed Circuit Board）。分野の名前と、成果物の記号に使う |
| ISO、IEC | 国際標準化機構（International Organization for Standardization）、国際電気標準会議（International Electrotechnical Commission） |
| SRR、PDR、CDR | システム要求レビュー（System Requirements Review）、基本設計レビュー（Preliminary Design Review）、詳細設計レビュー（Critical Design Review） |
| WAISO | 電子回路を規格に沿って設計するハーネスの名前（docs/waiso/README.md）。ここでのハーネスは、エージェントに作業の手順と道具を与える仕組みを指し、配線の束を指さない |
| qmd | Quarto で描画する Markdown のファイル（Quarto Markdown） |
| HTML | ウェブページを書く言語（HyperText Markup Language） |
| GUI | 画面で操作するユーザーインターフェース（Graphical User Interface）。管理 GUI は、WASo-JP の管理システムの画面を指す |
| API | プログラムから管理システムを呼ぶ口（Application Programming Interface） |
| SYRS | 成果物の記号。要求仕様 |
| SDP | 成果物の記号。開発の計画 |
| REVP | 成果物の記号。レビューの計画 |
| VERP | 成果物の記号。検証の計画 |
| VERR | 成果物の記号。検証の報告 |
| DOCL | 成果物の記号。ドキュメントの一覧 |
| HDR | 成果物の記号。各ドキュメントのヘッダー |
| ARCH | 成果物の記号。システムの構造と参照指定の表 |
| SCH | 成果物の記号。回路図 |
| BOM | 成果物の記号。部品表 |
| LAND | 成果物の記号。ランドパターンの選定 |
| ERC | 成果物の記号。ERC と DRC の結果の記録 |
| FAB | 成果物の記号。製造のデータ |
| ASM | 成果物の記号。組立てと受入れの基準の記録 |
| USRD | 成果物の記号。取扱説明書 |
| ACCP | 成果物の記号。受入れの計画 |
| MNTP | 成果物の記号。保守の計画 |
| YAML | データを書く形式の名前（YAML Ain't Markup Language） |
| SHA-256 | ファイルの内容から 256 ビットの値を求める関数の名前（Secure Hash Algorithm 256-bit） |
| ERC、DRC | 電気的な規則の検査（Electrical Rules Check）、設計規則の検査（Design Rules Check） |

成果物の記号は、docs/waiso-auth/pcb/process.md の成果物の表で定めた。

## 写したファイル

このディレクトリーの中身は、examples/led-indicator/ から写した。元の examples/led-indicator/ は変えていない。ディレクトリーの構成は、元と同じである。

写した qmd は、元の例の場所を「examples/led-indicator/ からの相対パス」と書いていた。この例の成果物は、まだ一つも承認していないので、写した後に、qmd の中の「examples/led-indicator/」を全て「examples/waiso-auth/pcb/」に置き換えた。変えたのは、この場所の文字列だけである。

各 qmd の先頭にある YAML のヘッダーには、元の例の作成者が、ISO 7200 のデータフィールドと、ISO 29845 のドキュメントの種類を書いた（規則 WD-1、WD-5〜WD-7）。このヘッダーが、成果物 HDR に当たる。ヘッダーの一覧は docs/docl.qmd にあるので、HDR のパスは docs/docl.qmd にした。

## 成果物の一覧と審査の結果

エージェントは、このプロジェクトを、`waso_organize_plan(root="examples/waiso-auth/pcb", model="waiso")` で管理システムの工程の表に登録した。モデル waiso の成果物の表は、docs/waiso-auth/pcb/process.md にある。

次の表は、CDR までに成熟度を求める 16 行の成果物である。パスは、`waso_organize_deliverable` で付けたパスである。基になるファイルは、`waso_organize_deliverable` の traces に指定したファイルである。人間が成果物を承認すると、管理システムは、パスのファイルと基になるファイルの内容から SHA-256 を求め、その値を記録する。

| 記号 | パス | 基になるファイル | 審査の型 | CDR で求める成熟度 | 状態 |
|---|---|---|---|---|---|
| SYRS | docs/syrs.qmd | docs/changes.qmd | 要求仕様 | Updated | レビュー中 |
| SDP | docs/sdp.qmd | docs/syrs.qmd | ドキュメント | Updated | レビュー中 |
| REVP | docs/revp.qmd | docs/sdp.qmd | ドキュメント | Updated（PDR で求めた値。CDR では新しい値を求めない。） | レビュー中 |
| VERP | docs/verp.qmd | docs/syrs.qmd | ドキュメント | Updated | レビュー中 |
| VERR | docs/verr.qmd | docs/verp.qmd、docs/erc-cdr.qmd | ドキュメント | Preliminary | レビュー中 |
| DOCL | docs/docl.qmd | docs/records/docl-A.qmd、docs/records/docl-B.qmd | ドキュメント | Updated | レビュー中 |
| HDR | docs/docl.qmd | — | ドキュメント | Updated | レビュー中 |
| ARCH | docs/arch.qmd | docs/syrs.qmd | ドキュメント | Updated | レビュー中 |
| SCH | kicad/led-indicator.kicad_sch | circuit/led_indicator.py、kicad/led-indicator.net | 回路図 | Baseline | レビュー中 |
| BOM | docs/bom.qmd | kicad/led-indicator.net | ドキュメント | Baseline | レビュー中 |
| LAND | docs/land.qmd | docs/bom.qmd | ドキュメント | Baseline | レビュー中 |
| PCB | kicad/led-indicator.kicad_pcb | circuit/led_indicator_pcb.py、kicad/led-indicator.kicad_pro | 基板 | Baseline | レビュー中 |
| ERC | docs/erc-cdr.qmd | docs/erc-pdr.qmd | ドキュメント | Baseline | レビュー中 |
| FAB | docs/fab.qmd | kicad/led-indicator.kicad_pcb | ドキュメント | Preliminary | レビュー中 |
| ASM | docs/asm.qmd | docs/bom.qmd | ドキュメント | Preliminary | レビュー中 |
| USRD | docs/usrd.qmd | docs/syrs.qmd | ドキュメント | Preliminary | レビュー中 |

成果物の表の ACCP と MNTP の行では、SRR から CDR までの列が「—」である。そのため、成果物の表は、ACCP と MNTP に、CDR までのレビューで成熟度を求めない。そのため、ACCP と MNTP は、パスを付けずに「未着手」のままにした。どちらも、pass_PCB(CDR) の式に入らない。

次の表は、`waiso_check(path, target)` の結果である。注意の所見は、全て、人間（H）が判定者である規則の所見である。これらの所見の判定の値は「人の確認」で、所見の分類は懸念事項である。

| パス | target | 差戻し | 注意 | 注意のうち人の確認 | 提出 |
|---|---|---|---|---|---|
| docs/syrs.qmd | 要求仕様 | 0 | 0 | 0 | できる |
| docs/sdp.qmd | ドキュメント | 0 | 0 | 0 | できる |
| docs/revp.qmd | ドキュメント | 0 | 0 | 0 | できる |
| docs/verp.qmd | ドキュメント | 0 | 0 | 0 | できる |
| docs/verr.qmd | ドキュメント | 0 | 0 | 0 | できる |
| docs/docl.qmd | ドキュメント | 0 | 0 | 0 | できる |
| docs/arch.qmd | ドキュメント | 0 | 0 | 0 | できる |
| kicad/led-indicator.kicad_sch | 回路図 | 0 | 5 | 5 | できる |
| kicad/led-indicator.net | ネットリスト | 0 | 0 | 0 | できる |
| docs/bom.qmd | ドキュメント | 0 | 0 | 0 | できる |
| docs/land.qmd | ドキュメント | 0 | 0 | 0 | できる |
| kicad/led-indicator.kicad_pcb | 基板 | 0 | 2 | 2 | できる |
| docs/erc-cdr.qmd | ドキュメント | 0 | 0 | 0 | できる |
| docs/erc-pdr.qmd | ドキュメント | 0 | 0 | 0 | できる |
| docs/fab.qmd | ドキュメント | 0 | 0 | 0 | できる |
| docs/asm.qmd | ドキュメント | 0 | 0 | 0 | できる |
| docs/usrd.qmd | ドキュメント | 0 | 0 | 0 | できる |
| docs/changes.qmd | ドキュメント | 0 | 0 | 0 | できる |

kicad/led-indicator.kicad_sch の審査では、規則 WE-1 で kicad-cli の ERC も実行した。ERC は、違反を出さなかった。kicad/led-indicator.kicad_pcb の審査では、kicad-cli の DRC と、ネットクラスの値の検査（conductor）も実行した。DRC と conductor は、違反を出さなかった。

docs/bom.qmd を型「部品表」で、docs/fab.qmd を型「製造データ」で審査すると、結果は「承認した規則はまだない」になる。この二つの型に当てる検査がないからである（.claude/skills/waiso-for-pcb/SKILL.md の「成果物の型」）。そのため、この二つは型「ドキュメント」で審査した。

circuit/ の 2 個の Python と kicad/led-indicator.kicad_pro は、成果物の型を持たないので、審査していない。SCH と PCB を承認すると、管理システムは、基になるファイルとして、これらのファイルの SHA-256 も記録する。

## 人の確認の一覧

次の 7 件は、判定者が人間の規則の所見である。人間が、管理 GUI の「所見」のビューで判定の値を決める。「見た値」の列は、エージェントがファイルを読んで見た値である。判定の値は決めていない。

| 規則 | 成果物 | 確かめる点 | 見た値 |
|---|---|---|---|
| WE-2 | kicad/led-indicator.kicad_sch | 十字に交わる 2 本の接続線をつなぐ交点に、接続の点がある | 回路図には、接続の点（junction）が 5 個ある |
| WE-3 | kicad/led-indicator.kicad_sch | XD1、RA1、PF1 の各参照指定と、その部品の図記号との位置の関係が、規則 WE-3 の文に合う | — |
| WE-7 | kicad/led-indicator.kicad_sch | 入力の XD1 の図記号を最も左か最も上に置き、RA1 と PF1 の図記号をその右か下に順に置いている | — |
| WE-14 | kicad/led-indicator.kicad_sch | IEC 60617 に図記号がない部品を、一般の図記号と限定の図記号の組合せで表している | 図記号は、KiCad のライブラリーの Device:R、Device:LED、Connector_Generic:Conn_01x02、power:+5V、power:GND、power:PWR_FLAG である |
| WE-16 | kicad/led-indicator.kicad_sch | 全ての図記号が、IEC 60617 の図記号か、その組合せである | 同上 |
| WP-24 | kicad/led-indicator.kicad_pcb | 極性のある PF1（LED_SMD:LED_0805_2012Metric）のフットプリントが、シルク印刷に極性の印を持つ | — |
| WP-48 | kicad/led-indicator.kicad_pcb | 取付け穴の周りの、ねじとワッシャーが触れる範囲に、ほかのネットの銅がない | 基板には、めっきしない穴（np_thru_hole）がない。スルーホールは XD1 の 2 個のパッドだけである |

## 承認とレビューを通る条件

成果物の状態を「承認」にするのは人間である。人間は、16 行の成果物を、それぞれ「CDR で求める成熟度」の列の値で承認する。承認するときは、`waso_organize_deliverable(root="examples/waiso-auth/pcb", code=記号, state="承認", maturity=成熟度)` を使う。

CDR を通る条件は、docs/waiso-auth/formalization/review.md の「レビューを通る条件」の式である。PCB の成果物では、式の ν(δ, k) が全て 0 である。そのため、条件は次の式になる。

```math
\mathrm{pass}_{\mathrm{PCB}}(\mathrm{CDR}) \iff \forall \delta \in \Delta_{\mathrm{PCB}} :\ \mu^{*}(\delta, \mathrm{CDR}) \text{ がある} \Rightarrow
\bigl(\sigma(\delta) = \text{承認} \land \hat\mu(\delta) \ge \mu^{*}(\delta, \mathrm{CDR}) \land \mathrm{submit}(\delta)\bigr) \lor \sigma(\delta) = \text{除外}
```

管理システムは、前のレビューで求めた成熟度を、後のレビューにも引き継ぐ。そのため、CDR を通る成果物は、SRR と PDR で求める成熟度も満たす。

条件は、次の手順で確かめる。

1. `waso_organize_state(root="examples/waiso-auth/pcb")` を呼ぶ。結果を読み、16 行の状態が全て「承認」であることと、各行の成熟度が「CDR で求める成熟度」以上であることを確かめる。承認の後にファイルが変わった成果物は、「要更新」になる。
2. 管理システムの API の /api/waiso-auth/gates?root=examples/waiso-auth/pcb で、SRR、PDR、CDR の passed が真であることを確かめる。unsubmittable が空なら、最新の審査で差戻しの所見を持つ成果物はない。
3. unsubmittable に記号があれば、その成果物のパスで `waiso_check` を呼び直し、差戻しの所見を直す。

submit(δ) は、成果物のパスを最後に審査したときの所見で決まる。基になるファイルの所見は、submit(δ) に入らない。

## 製造のデータの書き出し

製造のデータは、2026-11-24 に、人間が依頼 4 を承認した後に、fab/ に書き出した。製造のデータは、次のファイルから成る。

- ガーバー
- ドリル
- 部品表
- 実装の座標
- 電気試験のネットリスト

書き出しは取り消せない操作で、人間の承認が必要である。CDR に出す FAB は、書き出しの計画（docs/fab.qmd）である。CDR で FAB に求める成熟度は、Preliminary である。書き出しの承認は、`waiso_request` で依頼した（依頼 4）。書き出し先は fab/ である。エージェントは、人間が管理 GUI の「承認リクエスト」のビューで決めるまで、書き出しを始めない。

書き出しには、docs/fab.qmd の「書き出しの計画」の命令と引数を、そのまま使った。計画は KiCad 9.0.1 の kicad-cli を前提にしているが、この端末に入っている KiCad は 10.0.8（D:/Programs/KiCAD/bin/kicad-cli.exe）なので、10.0.8 で書き出した。書き出したファイルの一覧は fab/README.md にある。

## 使う手順

この節は、circuit/README.md が指す手順である。回路図、ネットリスト、基板は、次の順に作る。KICAD9_SYMBOL_DIR には、KiCad 9 の symbols のディレクトリーを入れる。

```
cd examples/waiso-auth/pcb
KICAD9_SYMBOL_DIR="C:/Program Files/KiCad/9.0/share/kicad/symbols" python circuit/led_indicator.py
"C:/Program Files/KiCad/9.0/bin/python.exe" -X utf8 circuit/led_indicator_pcb.py
```

作り直したファイルの内容が変わると、SHA-256 も変わる。前の審査の所見は、変わったファイルに当たらない。そのため、作り直した後は、`waiso_check` で審査し直す。承認した後に作り直した成果物は、「要更新」になる。

qmd は、Quarto で HTML に描画できる。

```
quarto render examples/waiso-auth/pcb/docs
```

## ディレクトリーの中身

| パス | 中身 |
|---|---|
| README.md | このファイル |
| docs/ | qmd で書いた成果物と、前の版の記録（docs/README.md） |
| circuit/ | 回路図、ネットリスト、基板を作る Python（circuit/README.md） |
| kicad/ | KiCad 9 の回路図、ネットリスト、基板、プロジェクトの設定（kicad/README.md） |
