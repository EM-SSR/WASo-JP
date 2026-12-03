# PCB の工程と成果物の表

## 範囲

WAISO は、電子回路を規格に沿って設計するハーネスの名前である（[README.md](../../waiso/README.md)）。この表は、WAISO で作成する成果物と、各レビューで成果物に求める成熟度を規定する（[formalization.md](../../waiso/formalization.md)「工程と成果物」）。WASo-JP harness の管理システムは、この表を参照する。そして、各成果物が各レビューを通れるかを判定する。読み手は、成果物を作成するエージェントと、工程を実行する人間である。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [waiso/formalization.md](../../waiso/formalization.md) | 工程と成果物の式 |
| [waiso/decisions.md](../../waiso/decisions.md) | WAISO のユーザーの決定 |
| [document-items.md](../../waiso/rules/document-items.md) | ドキュメントと記録の規則（WD-16、WD-17） |

## 表の読み方

### 列

表の 1 行は、情報項目 1 個に該当する。ISO/IEC/IEEE 15289 の箇条 10 に個別の項目がある成果物は、その項目を根拠に記載する。個別の項目がない成果物は、箇条 7 と箇条 9 の汎用の型で記載する。「15289 の型」の列は、15289 の汎用の型である。「15288 の工程」の列は、その成果物を作成する ISO/IEC/IEEE 15288 の工程である。SRR から ORR までの列は、そのレビューで求める成熟度である。6 個のレビューの名前は、「略語」の表と「レビューの列」の節にある。「なし」は、そのレビューで新しい成熟度を求めないことを表す。管理システムは、前のレビューで求めた成熟度を、後のレビューにも引き継ぐ。

### 成熟度

成熟度の値の名前は、NASA SP-2016-6105 の表 3.0-1 から取った。表 3.0-1 の Update は、この表では Updated と記載する。値の意味は次のとおりで、下の行ほど進んでいる。

| 成熟度 | 意味 |
|---|---|
| Initial | 最初の版。項目の枠と、分かっている値だけを記載する |
| Preliminary | 予備の版。全ての項目に案があるが、レビューで固定していない |
| Baseline | レビューで承認して固定した版。この後の変更は、構成管理に従って行う |
| Updated | Baseline の後に、承認した変更を反映した版 |
| Final | 最終の版。これより後の変更を見込まない |

「15289 の型」の列の値が記録である行は、作成した後に内容を変えない（規則 WD-17。[document-items.md](../../waiso/rules/document-items.md)）。そのため、記録の行の成熟度は、Baseline と「なし」だけで記載する。Baseline を記載した列は、そのレビューのために、新しい版の記録を作成することを表す。新しい版は別のファイルとして作成し、前の版のファイルは変えない。新しい版のパスを成果物に登録すると、organize の P-4 により、行の状態は「要更新」になる。行は、新しい版を承認するまで、レビューを通らない。記録の traces には、記録の対象の成果物を登録する。対象が変わったときも、P-4 により、記録の行は「要更新」になる。

### 根拠の水準

「根拠」の列は、「規格 箇条（水準）」の形で記載する。水準は次の三つである。

- 本文：規格の本文を参照して確認した。ECSS-E-ST-40C Rev.1 と NASA SP-2016-6105 Rev2 は、本文が無料で公開されている。以下では、この 2 本の版の記号を省いて記載する。
- 無料：無料で入手した目次を参照し、箇条の番号と題名を確認した。
- 知識：本文と目次を参照せず、知識で決定した。

この表の水準は、行の成果物と箇条の対応を確認した資料を表す。規則の表（[docs/waiso/rules](../../waiso/rules/README.md)）の水準は、規則の内容を確認した資料を表す。そのため、同じ箇条の水準が、二つの表で違うことがある。例えば、ISO/IEC/IEEE 15289 の箇条 9.2 の題名は、目次で Record -- Generic content と確認できる。そこで、この表では、記録の行の根拠を無料にした。規則 WD-16 は、記録が有する項目を規定する。項目は目次にないので、WD-16 の水準は知識である。

次の 3 本の目次は、VDE Verlag の無料プレビューで参照した（[入手した範囲の一覧](../../sources/standards/electronics/documentation/README.md)）。

- IEC 61082-1
- IEC 81346-1
- IEC 81346-2

IEC 60617 は図記号のデータベースの規格で、箇条に分割した目次がない。そのため、IEC 60617 の根拠には、箇条の番号の代わりに「全体」と記載する。ISO/IEC/IEEE 15289 の箇条 8.3 は、15288 の工程を情報項目に対応付ける表である。目次で分かるのは題名だけで、表の内容はまだ参照していない。そのため、どの行も「ISO/IEC/IEEE 15289 8.3（知識）」を根拠に含む。

## 略語

| 略語 | 元の用語 |
|---|---|
| ISO、IEC | 国際標準化機構（International Organization for Standardization）、国際電気標準会議（International Electrotechnical Commission） |
| IEEE | 米国電気電子学会（Institute of Electrical and Electronics Engineers） |
| IPC | 電子回路の基板と組立ての規格を発行する業界団体（Global Electronics Association。旧称は Association Connecting Electronics Industries）。IPC-2221 などの規格の名前に付く |
| ECSS | 欧州宇宙標準化協力機構（European Cooperation for Space Standardization） |
| NASA | 米国航空宇宙局（National Aeronautics and Space Administration） |
| SRR | システム要求レビュー（System Requirements Review） |
| PDR | 基本設計レビュー（Preliminary Design Review） |
| CDR | 詳細設計レビュー（Critical Design Review） |
| QR | 適格性確認レビュー（Qualification Review） |
| AR | 受入れレビュー（Acceptance Review） |
| ORR | 運用準備レビュー（Operational Readiness Review） |
| MDR、SDR | NASA のレビュー。ミッションの定義のレビュー（Mission Definition Review）と、システムの定義のレビュー（System Definition Review）。SRR と PDR の間に置く |
| SIR | NASA のレビュー。システムの統合のレビュー（System Integration Review）。CDR と ORR の間に置く |
| FRR | NASA のレビュー。飛行の準備のレビュー（Flight Readiness Review）。ORR の後に置く |
| SEMP | NASA のシステムズエンジニアリングの管理の計画（Systems Engineering Management Plan） |
| ERC、DRC | 電気的な規則の検査（Electrical Rules Check）、設計規則の検査（Design Rules Check） |
| KLC | KiCad のライブラリーの規約（KiCad Library Conventions） |

## 成果物の表

| 記号 | 成果物 | 15289 の型 | 15288 の工程 | SRR | PDR | CDR | QR | AR | ORR | 根拠 |
|---|---|---|---|---|---|---|---|---|---|---|
| SYRS | 要求仕様 | 仕様 | システム要求の定義 | Baseline | Updated | Updated | Final | なし | なし | ISO/IEC/IEEE 29148 9.5（無料）、ISO/IEC/IEEE 29148 5.2.5（無料）、ISO/IEC/IEEE 15289 10.60（無料）、ISO/IEC/IEEE 15288 6.4.3（無料）、ISO/IEC/IEEE 15289 8.3（知識）、NASA SP-2016-6105 表 3.0-1（本文） |
| SDP | 開発の計画 | 計画 | プロジェクトの計画 | Baseline | Updated | Updated | なし | なし | なし | ISO/IEC/IEEE 15289 10.16（無料）、ISO/IEC/IEEE 15288 6.3.1（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ECSS-E-ST-40C 表 A-1（本文）、NASA SP-2016-6105 表 3.0-1（本文） |
| REVP | レビューの計画 | 計画 | プロジェクトの評価と制御 | Baseline | Updated | なし | なし | なし | なし | ISO/IEC/IEEE 15289 7.3（無料）、ISO/IEC/IEEE 15288 6.3.2（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ECSS-E-ST-40C 表 A-1（本文） |
| VERP | 検証の計画 | 計画 | 検証 | Preliminary | Baseline | Updated | なし | なし | なし | ISO/IEC/IEEE 15289 10.72（無料）、ISO/IEC/IEEE 15288 6.4.9（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ECSS-E-ST-40C 表 A-1（本文）、NASA SP-2016-6105 表 3.0-1（本文） |
| ARCH | システムの構造と参照指定の表 | 記述 | システムのアーキテクチャーの定義 | なし | Baseline | Updated | なし | なし | なし | ISO/IEC/IEEE 15289 10.58（無料）、ISO/IEC/IEEE 15288 6.4.4（無料）、ISO/IEC/IEEE 15289 8.3（知識）、IEC 81346-1 5（無料）、IEC 81346-1 6（無料）、IEC 81346-2 4（無料）、IEC 81346-2 5（無料）、NASA SP-2016-6105 表 3.0-1（本文） |
| SCH | 回路図（SKiDL の Python と、そこから作成する KiCad の回路図） | 記述 | 設計の定義 | なし | Preliminary | Baseline | Updated | Final | なし | ISO/IEC/IEEE 15289 10.15（無料）、ISO/IEC/IEEE 15288 6.4.5（無料）、ISO/IEC/IEEE 15289 8.3（知識）、IEC 61082-1 5（無料）、IEC 61082-1 7.1（無料）、IEC 61082-1 7.4（無料）、IEC 61082-1 附属書 A（無料）、IEC 60617 全体（知識）、IPC-2612 3.2（無料）、IPC-2612 8.1（無料）、ISO 29845 4.4.3（無料）、ECSS-E-ST-40C 表 A-1（本文）、NASA SP-2016-6105 表 3.0-1（本文） |
| BOM | 部品表 | 仕様 | 設計の定義 | なし | Preliminary | Baseline | Updated | Final | なし | ISO 29845 4.7.3（無料）、IPC-2221 3.5（無料）、ISO/IEC/IEEE 15289 7.8（無料）、ISO/IEC/IEEE 15288 6.4.5（無料）、ISO/IEC/IEEE 15289 8.3（知識） |
| LAND | ランドパターンの選定 | 記述 | 設計の定義 | なし | Preliminary | Baseline | Final | なし | なし | IPC-7352 3（無料）、IPC-7352 3.4（無料）、IPC-7352 4.7（無料）、IPC-7352 6（無料）、ISO/IEC/IEEE 15289 7.2（無料）、ISO/IEC/IEEE 15288 6.4.5（無料）、ISO/IEC/IEEE 15289 8.3（知識） |
| PCB | 基板の設計データ | 記述 | 設計の定義 | なし | Preliminary | Baseline | Updated | Final | なし | IPC-2221 3.7（無料）、IPC-2221 6.3（無料）、IPC-2221 10.1（無料）、IPC-2152 5（無料）、ISO/IEC/IEEE 15289 10.15（無料）、ISO/IEC/IEEE 15288 6.4.5（無料）、ISO/IEC/IEEE 15289 8.3（知識） |
| ERC | ERC と DRC の結果の記録 | 記録 | 検証 | なし | Baseline | Baseline | Baseline | Baseline | なし | ISO/IEC/IEEE 15289 9.2（無料）、ISO/IEC/IEEE 15288 6.4.9（無料）、ISO/IEC/IEEE 15289 8.3（知識）、IPC-2221 6.3（無料）、IPC-2221 10.1（無料） |
| FAB | 製造のデータ（ガーバー、ドリル、部品表、実装の座標） | 仕様 | 実装 | なし | なし | Preliminary | Baseline | Final | なし | IPC-6012 1.3（無料）、IPC-6012 3（無料）、IPC-2611 3.3（無料）、ISO 29845 4.7.5（無料）、ISO/IEC/IEEE 15289 7.8（無料）、ISO/IEC/IEEE 15288 6.4.7（無料）、ISO/IEC/IEEE 15289 8.3（知識） |
| ASM | 組立てと受入れの基準の記録 | 記録 | 実装 | なし | なし | Baseline | Baseline | Baseline | なし | IPC J-STD-001 1.3（無料）、IPC J-STD-001 1.11（無料）、IPC-A-610 1.3（無料）、IPC-A-610 1.11（無料）、IPC-6012 4.2（無料）、ISO/IEC/IEEE 15289 9.2（無料）、ISO/IEC/IEEE 15288 6.4.7（無料）、ISO/IEC/IEEE 15289 8.3（知識） |
| VERR | 検証の報告 | 報告 | 検証 | Initial | Preliminary | Preliminary | Baseline | Updated | Final | ISO/IEC/IEEE 15289 10.74（無料）、ISO/IEC/IEEE 15288 6.4.9（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ECSS-E-ST-40C 表 A-1（本文）、NASA SP-2016-6105 表 3.0-1（本文） |
| ACCP | 受入れの計画 | 計画 | 移行 | なし | なし | なし | Baseline | Final | なし | ISO/IEC/IEEE 15289 10.2（無料）、ISO/IEC/IEEE 15288 6.4.10（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ECSS-E-ST-40C 表 A-1（本文） |
| USRD | 取扱説明書 | 記述 | 運用 | なし | なし | Preliminary | Baseline | Updated | Final | ISO/IEC/IEEE 15289 10.67（無料）、ISO/IEC/IEEE 15288 6.4.12（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ECSS-E-ST-40C 表 A-1（本文）、NASA SP-2016-6105 表 3.0-1（本文） |
| MNTP | 保守の計画 | 計画 | 保守 | なし | なし | なし | Preliminary | Baseline | Final | ISO/IEC/IEEE 15289 10.31（無料）、ISO/IEC/IEEE 15288 6.4.13（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ECSS-E-ST-40C 表 A-1（本文） |
| DOCL | ドキュメントの一覧 | 記録 | 情報管理 | Baseline | Baseline | Baseline | Baseline | Baseline | なし | ISO 29845 4.7.2（無料）、ISO/IEC/IEEE 15289 6.4（無料）、ISO/IEC/IEEE 15289 9.2（無料）、ISO/IEC/IEEE 15288 6.3.6（無料）、ISO/IEC/IEEE 15289 8.3（知識） |
| HDR | 各ドキュメントのヘッダー | 記録 | 情報管理 | Baseline | Baseline | Baseline | Baseline | Baseline | なし | ISO 7200 5（無料）、ISO 7200 5.3.8（無料）、IPC-2611 4.2（無料）、ISO/IEC/IEEE 15289 9.2（無料）、ISO/IEC/IEEE 15288 6.3.6（無料）、ISO/IEC/IEEE 15289 8.3（知識） |

## レビューの列

レビューの列は、ECSS-E-ST-40C の表 A-1 の列と同じである。ECSS-E-ST-40C は、レビューの定義を ECSS-M-ST-10 に任せている。ECSS-M-ST-10 は参照していないので、次の表の「決定すること」は、知識で記載した。

| 略語 | 名前 | 決定すること |
|---|---|---|
| SRR | システム要求レビュー | 要求仕様を固定する。開発の計画と、レビューの計画と、作成するドキュメントの一覧を決定する |
| PDR | 基本設計レビュー | システムの構造と参照指定、主な部品、検証の方法を決定する |
| CDR | 詳細設計レビュー | 詳細設計の成果物を固定し、試作に進めるかを決定する。固定するのは、成果物の表で CDR に Baseline を求める行の成果物である |
| QR | 適格性確認レビュー | 試作した基板の検証の結果から、設計が要求を満たすかを決定する |
| AR | 受入れレビュー | 引き渡す基板の製造と検査の記録から、受け入れるかを決定する |
| ORR | 運用準備レビュー | 取扱説明書と保守の計画がそろい、運用を始められるかを決定する |

## レビューと成熟度を選択した理由

次の表に、成果物ごとに、レビューと成熟度を選択した理由を記載する。この節では、規格を番号だけで記載する。例えば、15289 は ISO/IEC/IEEE 15289 を、2221 は IPC-2221 を指す。「要求の内容と本文で確認する点」は、知識の水準で決定した値と、その確認の方法である。どの行も、15289 の箇条 8.3 の表で、15288 の工程との対応を確認する。

| 記号 | 選択した理由 | 要求の内容と本文で確認する点 |
|---|---|---|
| SYRS | NASA の表 3.0-1 は、要求を SRR で Baseline にし、PDR と CDR で Update にする。QR では、試作した基板を要求に照らすので、Final にした | QR で Final にする値は知識で決定した。29148 の箇条 9.5 の項目 |
| SDP | ECSS の表 A-1 は、開発の計画を SRR と PDR に提出する。NASA の表 3.0-1 は、システムズエンジニアリングの管理の計画（SEMP）を SRR で Baseline にし、PDR から SIR まで Update にする | 15289 の箇条 10.16 の項目 |
| REVP | ECSS の表 A-1 は、レビューの計画を SRR と PDR に提出する。15289 の目次にはレビューの計画の項目がないので、型は箇条 7.3 の計画にした。レビューの計画は、SRR で Baseline にし、PDR で後のレビューの日程と参加者を反映して Updated にした | 15289 で、レビューの計画をどの情報項目に含めるか |
| VERP | NASA の表 3.0-1 は、検証と妥当性確認の計画を、PDR で Baseline にし、CDR で Update にする。ECSS の表 A-1 は、検証の計画を SRR と PDR に提出する | 15289 の箇条 10.72 の項目 |
| ARCH | NASA の表 3.0-1 は、アーキテクチャーの定義を、SRR と PDR の間のレビュー（MDR と SDR）で Baseline にする。ECSS の列にはこのレビューがないので、PDR で Baseline にした。参照指定（R1 や C3 のように、回路の中で部品を識別する記号）は、回路図と共に決定されるので、CDR で Updated にした。81346-1 の箇条 5 は構造の作成の方法を、箇条 6 は参照指定の構築の方法を扱う。81346-2 の箇条 4 はクラスの分類の方法の原則を、箇条 5 は物の固有の機能によるクラスの表を扱う | 81346-1 の箇条 5 と箇条 6 の規則と、81346-2 の箇条 4 の原則と、箇条 5 の表にあるクラスのコード。成熟度の値は知識で決定した |
| SCH | NASA の表 3.0-1 は、設計の解（design solution definition）を PDR で Preliminary、CDR で Baseline にする。ECSS の表 A-1 は、設計のドキュメントを PDR と CDR に提出する。QR では、CDR の後の変更を反映した版を Updated にし、AR では、引き渡す版を Final にした。61082-1 の箇条 5 は、情報の示し方を扱う。箇条 7.1 は線図の共通の規則を、箇条 7.4 は回路図を扱う。附属書 A は、図記号の作成の方法を扱う。60617 は図記号のデータベースで、箇条に分割した目次がないので、根拠は「全体」のままにした | 61082-1 の箇条 5、7.1、7.4、附属書 A の規則と、60617 から使用する図記号。QR と AR の値は知識で決定した |
| BOM | 部品表は回路図と同時に決定されるので、回路図と同じ値にした。2221 の箇条 3.5 は部品表を扱う | 値は全て知識で決定した。2221 の箇条 3.5 の要求 |
| LAND | 主な部品のパッケージは、PDR で決定される。ランドパターンは、CDR で、基板の設計の前に固定する。試作でランドパターンを確認する（7352 の箇条 6）ので、QR で Final にした。WAISO は、パラメーターの既定の値に KLC の値を使用する（[decisions.md](../../waiso/decisions.md) の決定 2） | 値は全て知識で決定した。7352 の箇条 6 の確認の方法 |
| PCB | 2221 の箇条 3.7 は、配置の評価を扱う。PDR では配置と層の構成の案を Preliminary にし、CDR で導体の幅と間隔（2221 の箇条 6.3 と 10.1、2152 の箇条 5）を固定する | 値は全て知識で決定した。2221 と 2152 の表と式 |
| ERC | ERC では回路図を、DRC では基板の設計データを検査する。どちらの記録も、検査した成果物と同じレビューに提出する。そのため、回路図が値を有する PDR から AR までの各レビューで、再検査した新しい版の記録を作成する。記録の行の値の決定の方法は、「成熟度」の節にある | 値は全て知識で決定した。ERC の規則の根拠になる 61082-1 の箇条 |
| FAB | CDR では、製造のデータの案を Preliminary にする。CDR で承認した後に、試作のために製造のデータを出力する。QR では試作に使用した版を Baseline にし、AR では引き渡す基板の版を Final にした。出力は、人間が承認する操作である（[decisions.md](../../waiso/decisions.md) の決定 11） | 値は全て知識で決定した。6012 の箇条 3 の要求のうち、製造の指示に記載する項目 |
| ASM | 組立ての等級（J-STD-001 と IPC-A-610 の箇条 1.3）は CDR で決め、その記録を出力する。QR では試作の検査の記録を、AR では引き渡す基板の検査の記録を、新しい版として出す | 値は全て知識で決定した。J-STD-001 と IPC-A-610 の箇条 1.11 にある受入れの要求と、6012 の箇条 4.2 にある受入れの試験 |
| VERR | ECSS の表 A-1 は、検証の報告を SRR から ORR までの全てのレビューに提出する。NASA の表 3.0-1 は、検証の結果を SIR で Initial、ORR で Preliminary、FRR で Baseline にする。WAISO では、試作の検証を完了する QR で Baseline にした。CDR では、CDR までの検証を追加した版を出力する。CDR で求める成熟度は、PDR と同じ Preliminary である | 値は全て知識で決定した。ECSS の表は、出力するレビューを決定するが、成熟度を決定していない。NASA の表は、WAISO と違うレビューの列を使用する。15289 の箇条 10.74 の項目 |
| ACCP | ECSS の表 A-1 は、受入れの試験の計画を QR と AR に提出する。受入れの計画は、試作の検証の結果を基に、引き渡す基板の受入れの試験を決定する。そのため、QR で Baseline にし、AR で Final にした | 15288 の工程を移行にしたのは知識による。15289 の箇条 10.2 の項目 |
| USRD | ECSS の表 A-1 は、取扱説明書を CDR、QR、AR に提出する。NASA の表 3.0-1 は、運用の手順を CDR で Preliminary、SIR で Baseline、ORR と FRR で Update にする。WAISO では、試作の後の QR で Baseline にし、運用を開始する ORR で Final にした | 15289 の箇条 10.67 の項目 |
| MNTP | ECSS の表 A-1 は、保守の計画を QR、AR、ORR に提出する | 値は知識で決定した。15289 の箇条 10.31 の項目 |
| DOCL | 作成するドキュメントは SRR で決定され、各レビューで増える。29845 の箇条 4.7.2 は、ドキュメントの一覧を種類の一つにしている。一覧は 15289 の型にないので、記録にした。各レビューでは、ドキュメントを追加した新しい版の一覧を作成する。前の版の一覧は変えない | 値は全て知識で決定した。29845 の箇条 4.7.2 の定義 |
| HDR | ヘッダーの項目（7200 の箇条 5）は SRR で決め、ドキュメントの新しい版には、新しいヘッダーを付ける。前の版のヘッダーは変えない。ドキュメントの状態（箇条 5.3.8）は、レビューで承認した成熟度に合わせる | 値は全て知識で決定した。7200 の箇条 5 の各項目の要否 |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-25 | 記録の行の成熟度を、規則 WD-17 に合う決定の方法（Baseline と「なし」だけ）に統一した。根拠の水準と、規則の表の水準の関係を記載した |
