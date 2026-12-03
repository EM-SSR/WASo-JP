# CAD の工程と成果物の表

## 範囲

waiso-for-cad は、機械の設計（CAD。Computer-Aided Design、コンピューターによる設計）を規格に沿って審査するプロファイルである（[README.md](README.md)）。この表は、CAD の成果物と、各レビューで成果物に求める成熟度を規定する（[formalization.md](formalization.md)「工程と成果物」）。WASo-JP harness の管理システムは、この表を参照し、工程のモデル waiso-cad に登録する。そして、各成果物が各レビューを通れるかを判定する。読み手は、成果物を作成するエージェントと、工程を実行する人間である。

表の形は、PCB（プリント基板。Printed Circuit Board）の表（[pcb/process.md](../pcb/process.md)）と同じである。表は 18 行からなる。

- 11 行は、PCB の表と同じ成果物である。
- 7 行は、CAD の成果物である（formalization.md「工程と成果物」）。このうち、BOM と FAB の記号は、PCB の表にもある。CAD では、BOM は機械の部品表で、FAB は製造に引き渡す STEP のデータである。内容が PCB と違うので、CAD の行に含める。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization.md](formalization.md)、[decisions.md](../decisions.md) | 工程と成果物の式、ユーザーの決定 |
| [pcb/process.md](../pcb/process.md) | 共通の 11 行の理由と、根拠の水準の決定の方法 |

## 表の読み方

### 列

表の 1 行は、情報項目 1 個に該当する。「15289 の型」の列は、ISO/IEC/IEEE 15289 の汎用の型である。「15288 の工程」の列は、その成果物を作成する ISO/IEC/IEEE 15288 の工程である。SRR（システム要求レビュー）から ORR（運用準備レビュー）までの 6 列は、そのレビューで求める成熟度である。「なし」は、そのレビューで新しい成熟度を求めないことを表す。管理システムは、前のレビューで求めた成熟度を、後のレビューにも引き継ぐ。

解析の報告書（成果物の表の記号 ANA）には、成熟度のほかに、もう一つの条件がある。米国食品医薬品局（FDA）の 2023 年のガイダンスは、解析のモデルの信頼性を評価する手順を、9 段に分類する（[原文](../../sources/standards/mechanical/simulation/fda-2023-fda-2021-d-0980-credibility-cms.txt)の V 節）。報告書は、各レビューまでに、規定された番号までの手順を終えなければならない。例えば、SRR では手順 1〜3 を完了する。式では、報告書が完了した手順の番号 $\hat\nu$ が、$\nu(\text{ANA}, k)$ 以上のときに、報告書はレビュー $k$ を通る。手順の一覧と条件は、「解析の報告書の手順」の節にある。

### レビュー

レビューの列は、PCB の表と同じく、ECSS-E-ST-40C の表 A-1 の列である（[decisions.md](../decisions.md) の決定 14）。ECSS-M-ST-10 は参照していないので、次の表の「決定すること」は、知識で記載した。解析の報告書の手順を完了するレビューは、decisions.md の決定 22 による。

| 略語 | 名前 | 決定すること |
|---|---|---|
| SRR | システム要求レビュー | 次のことを行う。<br>・要求仕様を固定する<br>・開発の計画を決定する<br>・レビューの計画を決定する<br>・作成するドキュメントの一覧を決定する<br>・解析の報告書では、FDA 2023 の手順 1〜3 を完了する |
| PDR | 基本設計レビュー | 次のことを行う。<br>・システムの構造、主な部品、検証の方法を決定する<br>・解析の報告書では、手順 4〜6 を完了する |
| CDR | 詳細設計レビュー | 詳細設計の成果物を固定し、試作に進めるかを決定する。解析の報告書では、手順 7〜9 を完了する |
| QR | 適格性確認レビュー | 試作品の検証の結果から、設計が要求を満たすかを決定する |
| AR | 受入れレビュー | 引き渡す製品の製造と検査の記録から、受け入れるかを決定する |
| ORR | 運用準備レビュー | 取扱説明書と保守の計画がそろい、運用を始められるかを決定する |

### 成熟度

成熟度の値は、PCB の表と同じで、NASA SP-2016-6105 の表 3.0-1 から取った。表 3.0-1 の Update は、この表では Updated と記載する。下の行ほど進んでいる。

| 成熟度 | 意味 |
|---|---|
| Initial | 最初の版。項目の見出しと、分かっている値だけを記載する |
| Preliminary | 予備の版。全ての項目に案があるが、レビューで固定していない |
| Baseline | レビューで承認して固定した版。この後の変更は、構成管理に従って行う |
| Updated | Baseline の後に、承認した変更を反映した版 |
| Final | 最終の版。これより後の変更を見込まない |

「15289 の型」の列の値が記録である行は、作成した後に内容を変えない（規則 WD-17。[document-items.md](../../waiso/rules/document-items.md)）。そのため、記録の行の成熟度は、Baseline と「なし」だけで記載する。Baseline を記載した列は、そのレビューのために、新しい版の記録を作成することを表す。新しい版は別のファイルとして作成し、前の版のファイルは変えない。新しい版のパスを成果物に登録すると、organize の P-4 により、行の状態は「要更新」になる。行は、新しい版を承認するまで、レビューを通らない。記録の traces には、記録の対象の成果物を登録する。対象が変わったときも、P-4 により、記録の行は「要更新」になる。

### 根拠の水準

「根拠」の列は、「規格 箇条（水準）」の形で記載する。水準は次の三つである。

- 本文：規格の本文を参照して確認した。次の 5 本は、本文が無料で公開されている。以下では、この 5 本の版の記号を省いて記載する。
  - ECSS-E-ST-40C Rev.1
  - NASA SP-2016-6105 Rev2
  - NASA-STD-7009B
  - FDA の 2016 年のガイダンス（FDA 2016。[ガイダンスのページの写し](../../sources/standards/mechanical/simulation/fda-2016-guidance-page.md)）
  - FDA の 2023 年のガイダンス（FDA 2023。[ガイダンスのページの写し](../../sources/standards/mechanical/simulation/fda-2023-guidance-page.md)）
- 無料：無料で入手した目次を参照し、箇条の番号と題名を確認した。
- 知識：本文と目次を参照せず、知識で決定した。

この表の水準と、規則の表の水準の関係は、PCB の表の「根拠の水準」にある。

製図の ISO 規格は、iso.org のプレビューで目次を参照した（[mechanical の一覧](../../sources/standards/mechanical/README.md)）。CAx-IF は、STEP（STandard for the Exchange of Product model data。製品データの交換の規格 ISO 10303）の実装を相互に試験する団体である。この表は、CAx-IF の推奨手順のうち、次の 2 本を根拠に使用する。

- PMI（製品と製造の情報）の推奨手順の版 4.1
- GVP（形状の検証用のプロパティー）の推奨手順の版 4.6

どちらも全文が無料であるが、この表のために参照したのは目次だけである。そのため、水準は無料にした。

ISO 10303-242 と 10303-59 は、iso.org の概要のページだけを参照した。目次を参照していないので、根拠には箇条の番号の代わりに「全体」と記載し、水準を知識にした。15289 の箇条 8.3 は、15288 の工程を情報項目に対応付ける表である。PCB の表と同じく、その内容はまだ参照していない。そのため、どの行も「ISO/IEC/IEEE 15289 8.3（知識）」を根拠に含む。

## 略語

次の略語の元の用語は、PCB の表の「略語」にある。

- SRR から ORR までのレビュー
- ISO、IEC、IEEE
- ECSS、NASA

この表で追加する略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| FDA | 米国食品医薬品局（Food and Drug Administration） |
| V&V 40 | ASME（米国機械学会。American Society of Mechanical Engineers）の規格 V&V 40。医療機器の計算モデルの信頼性を、検証と妥当性確認で評価する方法を規定する |
| BOM | 部品構成表（Bill of Materials） |
| ERC | 電気的な規則の検査（Electrical Rules Check）。PCB の表で記号 ERC を有する行は、ERC と設計規則の検査（DRC。Design Rules Check）の結果の記録である |
| VTK | 解析の結果を可視化するライブラリーと、そのファイルの形式（Visualization Toolkit） |
| AP242 | STEP の応用規格 ISO 10303-242（Application Protocol 242） |
| qmd | ドキュメントの処理系 Quarto が参照する Markdown のファイルの形式 |
| STEP | 製品データの交換の規格 ISO 10303（STandard for the Exchange of Product model data） |
| PMI | 製品と製造の情報（Product and Manufacturing Information） |
| GVP | 形状の検証用のプロパティー（Geometric Validation Properties）。体積、表面積、重心のように、送り手が STEP のファイルに記載し、受け手が形状から再計算して比べる値 |
| PDF | 印刷の体裁を保つドキュメントの形式（Portable Document Format） |
| DXF | CAD の図面を交換する形式（Drawing Exchange Format） |
| CAx-IF | STEP の実装を相互に試験する団体（CAx Implementor Forum） |
| COU | 使用の文脈（context of use）。モデルを何に使用するかの記述 |

## 成果物の表

| 記号 | 成果物 | 15289 の型 | 15288 の工程 | SRR | PDR | CDR | QR | AR | ORR | 根拠 |
|---|---|---|---|---|---|---|---|---|---|---|
| SYRS | 要求仕様 | 仕様 | システム要求の定義 | Baseline | Updated | Updated | Final | なし | なし | ISO/IEC/IEEE 29148 9.5（無料）、ISO/IEC/IEEE 29148 5.2.5（無料）、ISO/IEC/IEEE 15289 10.60（無料）、ISO/IEC/IEEE 15288 6.4.3（無料）、ISO/IEC/IEEE 15289 8.3（知識）、NASA SP-2016-6105 表 3.0-1（本文） |
| SDP | 開発の計画 | 計画 | プロジェクトの計画 | Baseline | Updated | Updated | なし | なし | なし | ISO/IEC/IEEE 15289 10.16（無料）、ISO/IEC/IEEE 15288 6.3.1（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ECSS-E-ST-40C 表 A-1（本文）、NASA SP-2016-6105 表 3.0-1（本文） |
| REVP | レビューの計画 | 計画 | プロジェクトの評価と制御 | Baseline | Updated | なし | なし | なし | なし | ISO/IEC/IEEE 15289 7.3（無料）、ISO/IEC/IEEE 15288 6.3.2（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ECSS-E-ST-40C 表 A-1（本文） |
| VERP | 検証の計画 | 計画 | 検証 | Preliminary | Baseline | Updated | なし | なし | なし | ISO/IEC/IEEE 15289 10.72（無料）、ISO/IEC/IEEE 15288 6.4.9（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ECSS-E-ST-40C 表 A-1（本文）、NASA SP-2016-6105 表 3.0-1（本文） |
| ARCH | システムの構造と参照指定の表 | 記述 | システムのアーキテクチャーの定義 | なし | Baseline | Updated | なし | なし | なし | ISO/IEC/IEEE 15289 10.58（無料）、ISO/IEC/IEEE 15288 6.4.4（無料）、ISO/IEC/IEEE 15289 8.3（知識）、IEC 81346-1 5（無料）、IEC 81346-1 6（無料）、IEC 81346-2 4（無料）、IEC 81346-2 5（無料）、NASA SP-2016-6105 表 3.0-1（本文） |
| MDL | 3D モデル（STEP AP242） | 記述 | 設計の定義 | なし | Preliminary | Baseline | Updated | Final | なし | ISO/IEC/IEEE 15289 10.15（無料）、ISO/IEC/IEEE 15288 6.4.5（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ISO 29845 4.3.2（無料）、ISO 29845 4.3.3（無料）、ISO 29845 4.3.7（無料）、ISO 16792 6（無料）、ISO 16792 7.3（無料）、ISO 10303-242 全体（知識）、CAx-IF の PMI の推奨手順 6（無料）、CAx-IF の GVP の推奨手順 4.7（無料）、ECSS-E-ST-40C 表 A-1（本文）、NASA SP-2016-6105 表 3.0-1（本文） |
| DRW | 2D 図面（PDF、DXF、AP242 の表示の PMI と保存したビュー） | 記述 | 設計の定義 | なし | Preliminary | Baseline | Updated | Final | なし | ISO/IEC/IEEE 15289 10.15（無料）、ISO/IEC/IEEE 15288 6.4.5（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ISO 29845 4.2.1（無料）、ISO 29845 4.2.2（無料）、ISO 128-1 5（無料）、ISO 129-1 4（無料）、ISO 129-1 6（無料）、ISO 5457 4（無料）、ISO 6433 4（無料）、ISO 16792 7.4（無料）、ISO 286-2 4（無料）、ISO 286-2 5（無料）、CAx-IF の PMI の推奨手順 9.4（無料） |
| BOM | 部品表 | 仕様 | 設計の定義 | なし | Preliminary | Baseline | Updated | Final | なし | ISO 29845 4.7.1（無料）、ISO 29845 4.7.3（無料）、ISO 7573 5（無料）、ISO/IEC/IEEE 15289 7.8（無料）、ISO/IEC/IEEE 15288 6.4.5（無料）、ISO/IEC/IEEE 15289 8.3（知識） |
| MESH | メッシュと解析の結果（CalculiX の入力のファイル inp と結果のファイル frd、VTK の形式のファイル） | 記録 | システムの分析 | なし | Baseline | Baseline | Baseline | Baseline | なし | ISO/IEC/IEEE 15289 9.2（無料）、ISO/IEC/IEEE 15288 6.4.6（無料）、ISO/IEC/IEEE 15289 8.3（知識）、FDA 2016 VIII（本文）、FDA 2016 IX（本文）、FDA 2016 XI（本文）、FDA 2023 V（本文） |
| ANA | 解析の報告書（qmd） | 報告 | システムの分析 | Initial | Preliminary | Baseline | Updated | Final | なし | ISO/IEC/IEEE 15289 7.6（無料）、ISO/IEC/IEEE 15288 6.4.6（無料）、ISO/IEC/IEEE 15289 8.3（知識）、FDA 2023 V（本文）、FDA 2023 付録 2（本文）、FDA 2016 I〜XV（本文）、NASA-STD-7009B 4.3.8（本文） |
| CHK | 検査の結果の記録 | 記録 | 検証 | なし | Baseline | Baseline | Baseline | Baseline | なし | ISO/IEC/IEEE 15289 9.2（無料）、ISO/IEC/IEEE 15288 6.4.9（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ISO 10303-59 全体（知識）、CAx-IF の GVP の推奨手順 4.13（無料）、CAx-IF の PMI の推奨手順 10（無料） |
| FAB | 製造に引き渡す STEP のデータ | 仕様 | 実装 | なし | なし | Preliminary | Baseline | Final | なし | ISO/IEC/IEEE 15289 7.8（無料）、ISO/IEC/IEEE 15288 6.4.7（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ISO 16792 4（無料）、ISO 10303-242 全体（知識） |
| VERR | 検証の報告 | 報告 | 検証 | Initial | Preliminary | Preliminary | Baseline | Updated | Final | ISO/IEC/IEEE 15289 10.74（無料）、ISO/IEC/IEEE 15288 6.4.9（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ECSS-E-ST-40C 表 A-1（本文）、NASA SP-2016-6105 表 3.0-1（本文） |
| ACCP | 受入れの計画 | 計画 | 移行 | なし | なし | なし | Baseline | Final | なし | ISO/IEC/IEEE 15289 10.2（無料）、ISO/IEC/IEEE 15288 6.4.10（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ECSS-E-ST-40C 表 A-1（本文） |
| USRD | 取扱説明書 | 記述 | 運用 | なし | なし | Preliminary | Baseline | Updated | Final | ISO/IEC/IEEE 15289 10.67（無料）、ISO/IEC/IEEE 15288 6.4.12（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ECSS-E-ST-40C 表 A-1（本文）、NASA SP-2016-6105 表 3.0-1（本文） |
| MNTP | 保守の計画 | 計画 | 保守 | なし | なし | なし | Preliminary | Baseline | Final | ISO/IEC/IEEE 15289 10.31（無料）、ISO/IEC/IEEE 15288 6.4.13（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ECSS-E-ST-40C 表 A-1（本文） |
| DOCL | ドキュメントの一覧 | 記録 | 情報管理 | Baseline | Baseline | Baseline | Baseline | Baseline | なし | ISO 29845 4.7.2（無料）、ISO/IEC/IEEE 15289 6.4（無料）、ISO/IEC/IEEE 15289 9.2（無料）、ISO/IEC/IEEE 15288 6.3.6（無料）、ISO/IEC/IEEE 15289 8.3（知識） |
| HDR | 各ドキュメントのヘッダー | 記録 | 情報管理 | Baseline | Baseline | Baseline | Baseline | Baseline | なし | ISO 7200 5（無料）、ISO 7200 5.3.8（無料）、ISO 16792 5.4（無料）、ISO/IEC/IEEE 15289 9.2（無料）、ISO/IEC/IEEE 15288 6.3.6（無料）、ISO/IEC/IEEE 15289 8.3（知識） |

## レビューと成熟度を選択した理由

次の行の値と根拠は、PCB の表と同じである。理由と、要求の内容と本文で確認する点は、PCB の表で同じ記号を有する行にある。

- SYRS、SDP、REVP、VERP
- VERR、ACCP
- USRD、MNTP
- DOCL

機械の設計でも、次の成果物は、電子回路と同じレビューで固定する。そのため、これらの値を変えなかった。

- 要求の成果物
- 計画の成果物
- 検証の成果物
- 運用の成果物
- ドキュメントの管理の成果物

ほかの行の理由を、次の表に記載する。規格は番号だけで記載する。例えば、29845 は ISO 29845 を、16792 は ISO 16792 を指す。

| 記号 | 選択した理由 | 要求の内容と本文で確認する点 |
|---|---|---|
| ARCH | 値と根拠は PCB の表と同じである。機械の設計では、参照指定は、回路図でなく、3D モデルのアセンブリーと共に決定される。そのため、3D モデルを Baseline にする CDR で Updated にした | PCB の表で ARCH の行に記載した点と同じ |
| MDL | NASA の表 3.0-1 は、設計の解を PDR で Preliminary、CDR で Baseline にする。ECSS の表 A-1 は、設計のドキュメントを、PDR と CDR で出力する成果物にしている。QR では CDR の後の変更を反映した版を Updated に、AR では引き渡す版を Final にした。29845 の箇条 4.3 は、部品とアセンブリーのモデルと、注記を付けた設計モデルを扱う。16792 の箇条 6 と 7.3 は、設計モデルとモデルに求める要求を扱う | QR と AR の値は知識で決定した。また、PMI と保存したビューを表す 10303-242 の実体を、本文で確認する |
| DRW | 2D 図面は、3D モデルと同じ FreeCAD のドキュメントから出力する。そして、$\psi_{\text{2D=3D}}$ の検査は、2D 図面の注記を、3D モデルの注記と比べる（[formalization.md](formalization.md)「2D 図面」）。そのため、3D モデルと同じ値にした。128-1 の箇条 5 は製図の基本の要求を、129-1 の箇条 4 と 6 は寸法と寸法公差の示し方を扱う。5457 の箇条 4 は図面の様式を、6433 の箇条 4 は照合番号の示し方を扱う。286-2 の箇条 4 と 5 は、穴と軸の許容差の表である。$\psi_{\text{286}}$ は、この表を使用する | 値は全て知識で決定した。128-1 の箇条 5 と、129-1 の箇条 4 と 6 の規則 |
| BOM | 部品表は、3D モデルのアセンブリーと同時に決定されるので、3D モデルと同じ値にした。29845 は、部品を列挙する部品表（箇条 4.7.1）と、製品の構成を階層で示す部品構成表（BOM。箇条 4.7.3）を、別の種類のドキュメントにしている。この表の BOM の行は両方に該当するので、両方を根拠にした。7573 の箇条 5 は、部品表の欄を扱う | 値は全て知識で決定した。7573 の箇条 5.2 の欄 |
| MESH | 解析のメッシュは、3D モデルから作成する。そのため、3D モデルの案が出る PDR から、新しい版を作成する。CDR の版は、FDA 2023 の手順 7 で証拠を作成するのに使用した版である。QR の版は、CDR の後の設計の変更を反映して再解析した版である。値の決定の方法は、「成熟度」の節の記録の行の決定の方法による。FDA 2016 の VIII はメッシュを、IX はソルバーを、XI は結果を扱う | 値は全て知識で決定した |
| ANA | 決定 22 は、FDA 2023 の手順 1〜3 を SRR までに、4〜6 を PDR までに、7〜9 を CDR までに完了すると規定する。SRR では手順 1〜3 の節だけがあるので、Initial にした。PDR では、手順 4〜6 で証拠の計画と目標がそろい、手順 7〜9 に案ができるので、Preliminary にした。CDR では、手順 9 で報告書をまとめるので、Baseline にした。QR では、試作の試験の結果を妥当性確認の証拠に追加した版を Updated にする。AR では、引き渡す設計の版を Final にする | QR と AR の値は知識で決定した。V&V 40 の本文のうち、FDA 2023 の表 1 が手順に対応付ける箇条（2.4、3〜7） |
| CHK | 検査の記録は、検査した 3D モデルと同じレビューに提出する。そのため、3D モデルが値を有する PDR から AR までの各レビューで、新しい版の記録を作成する。PCB の表で記号 ERC を有する行と、同じ決定の方法である | 10303-59 のしきい値の型と、等号の扱い（formalization.md「3D モデル」） |
| FAB | PCB の表の FAB と同じ決定の方法である。CDR では、製造に引き渡す STEP の案を Preliminary にする。CDR で承認した後に、試作のために STEP を出力する。QR では試作に使用した版を Baseline に、AR では引き渡す版を Final にした。出力は、人間が承認する操作 $H_{\mathrm{ap}}$ に入る（formalization.md「工程と成果物」） | 値は全て知識で決定した。また、製造に引き渡すデータに 10303-242 が求める実体を、本文で確認する |
| HDR | 値は PCB の表と同じである。PCB の表は、IPC-2611 の箇条 4.2 を根拠にする。この箇条は、基板の設計データのヘッダーを扱う。CAD では、その代わりに、16792 の箇条 5.4（管理のデータ）を根拠にした | 16792 の箇条 5.4 の項目と、7200 の箇条 5 の項目の対応 |

## 解析の報告書の手順

この節の内容は、[process-analysis-report.md](process-analysis-report.md) にある。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-25 | 記録の行の成熟度を、規則 WD-17 に合う決定の方法（Baseline と「なし」だけ）に統一した。根拠の水準と、規則の表の水準の関係を記載した |
| 2026-11-30 | 構造の規則 F-1 の字数の最大値を超えたので、節「解析の報告書の手順」を [process-analysis-report.md](process-analysis-report.md) に分割した。語彙を分野の標準の用語に修正した |
