# Software の工程と成果物の表

## 範囲

waiso-for-software は、ソフトウェアの成果物を規格に沿って審査するプロファイルである（[README.md](README.md)）。このファイルの「成果物の表」の節は、Software の成果物と、各レビューで成果物に求める成熟度を規定する（[formalization.md](formalization.md)「工程と成果物」）。WASo-JP harness の管理システムは、成果物の表を参照し、工程のモデルに登録する。そして、各成果物が各レビューを通れるかを判定する。読み手は、成果物を作成するエージェントと、工程を実行する人間である。

表の形は、CAD の表（[cad/process.md](../cad/process.md)）と同じである。表は 25 行からなる。

- 11 行は、CAD の表のうち PCB の表と共通の 11 行と、同じ成果物である。値と根拠も、CAD の表と同じにした。
- 14 行は、Software の成果物である。ECSS-E-ST-40C の表 A-1 のドキュメントの一覧（DRL）と、ECSS-Q-ST-80C の 6.2.2 から選択した。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization.md](formalization.md) | 工程の列 $\Phi_{\text{SW}}$ と、各レビューで承認するファイル |
| [cad/process.md](../cad/process.md)、[pcb/process.md](../pcb/process.md) | 共通の行の値と、選択した理由 |
| [software-standards](../survey/software-standards.md) | ECSS のレビューと成果物の調査 |
| [decisions.md](../decisions.md) | 決定 14、34、42、45 |

## 表の読み方

### 列

表の 1 行は、情報項目 1 個に該当する。「15289 の型」の列は、ISO/IEC/IEEE 15289 の汎用の型である。「工程」の列は、その成果物を作成する工程である。共通の行は ISO/IEC/IEEE 15288 の工程で、Software の行は ISO/IEC/IEEE 12207:2026 の工程である。ECSS-E-ST-40C の表 A-1 は、各成果物を追加するファイルを規定する。Software の行のファイルは、「レビューと成熟度を選択した理由」の表に記載する。SRR から ORR までの 6 列は、そのレビューで求める成熟度である。「なし」は、そのレビューで新しい成熟度を求めないことを表す。管理システムは、前のレビューで求めた成熟度を、後のレビューにも引き継ぐ。

### レビュー

レビューの列は、ECSS-E-ST-40C の 5.3.4 の列である（[decisions.md](../decisions.md) の決定 14、34）。各レビューで承認するファイルは、ECSS-E-ST-40C の本文による。

| 略語 | 名前 | 承認するファイルと決定すること |
|---|---|---|
| SRR | システム要求レビュー | RB。要求のベースラインを、全ての利害関係者が承認する（5.3.4.1） |
| PDR | 基本設計レビュー | TS、DDF、DJF、MGT。技術仕様と要求のベースラインの適合、構造、インターフェース、計画を確認する（5.3.4.2） |
| CDR | 詳細設計レビュー | DDF、DJF。詳細設計、コード、ユーザーマニュアル、単体試験と結合と妥当性確認の完全さを確認する（5.3.4.3） |
| QR | 適格性確認レビュー | RB、TS、DDF、DJF、MGT、MF。検証と妥当性確認を完了したことを確認する（5.3.4.4） |
| AR | 受入れレビュー | RB、TS、DDF、DJF、MGT、MF。運用の環境でソフトウェアを受け入れる（5.3.4.5） |
| ORR | 運用準備レビュー | OP。運用の試験の結果を確認する（5.9） |

ECSS-E-ST-40C は、PDR の前の SWRR と、CDR の前の DDR も認める。SWRR と DDR は、PDR と CDR の一部を先に行うレビューなので、この表の列に追加しない。

### 成熟度

成熟度の値は、CAD の表と同じで、NASA SP-2016-6105 の表 3.0-1 から取った。下の値ほど進んでいる。

| 成熟度 | 意味 |
|---|---|
| Initial | 最初の版。項目の見出しと、分かっている値だけを記載する |
| Preliminary | 予備の版。全ての項目に案があるが、レビューで固定していない |
| Baseline | レビューで承認して固定した版。この後の変更は、構成管理に従って行う |
| Updated | Baseline の後に、承認した変更を反映した版 |
| Final | 最終の版。これより後の変更を見込まない |

「15289 の型」の列の値が記録である行は、作成した後に内容を変えない（規則 WD-17。[document-items.md](../../waiso/rules/document-items.md)）。そのため、記録の行の成熟度は、Baseline と「なし」だけで記載する。Baseline を記載した列は、そのレビューのために、新しい版の記録を作成することを表す。新しい版は別のファイルとして作成し、前の版のファイルは変えない。新しい版のパスを成果物に登録すると、organize の P-4 により、行の状態は「要更新」になる。行は、新しい版を承認するまで、レビューを通らない。記録の traces には、記録の対象の成果物を登録する。対象が変わったときも、P-4 により、記録の行は「要更新」になる。

### 根拠の水準

「根拠」の列は、「規格 箇条（水準）」の形で記載する。水準は、CAD の表と同じ 3 個である。

- 本文：規格の本文を参照して確認した。この表では、次の 3 本が本文の水準である。
  - ECSS-E-ST-40C Rev.1（5.3.4、5.8.3、5.9、表 A-1、附属書 Q）
  - ECSS-Q-ST-80C Rev.2（6.2.2。[software-languages](../survey/software-languages.md) の調査が参照した）
  - NASA SP-2016-6105 Rev2（共通の行）
- 無料：無料で入手した目次を参照し、箇条の番号と題名を確認した。12207:2026 の工程の番号は、OBP の試し読みの目次による（[software-standards](../survey/software-standards.md)「工程とレビュー」）。
- 知識：本文と目次を参照せず、知識で決定した。

この表の水準は、行の成果物と箇条の対応を確認した資料を表す。規則の表（[docs/waiso/rules](../../waiso/rules/README.md)）の水準は、規則の内容を確認した資料を表す。そのため、同じ箇条の水準が、二つの表で違うことがある。例えば、ISO/IEC/IEEE 15289 の箇条 9.2 の題名は、目次で Record -- Generic content と確認できる。そこで、この表では、記録の行の根拠を無料にした。規則 WD-16 は、記録が有する項目を規定する。項目は目次にないので、WD-16 の水準は知識である。

ISO/IEC/IEEE 15289 の箇条 8.4 は、12207 の工程を情報項目に対応付ける。箇条 8.4 の内容はまだ参照していないので、Software の行は「ISO/IEC/IEEE 15289 8.4（知識）」を根拠に含む。ECSS-E-ST-40C の表 A-1 は、PDF のテキストで印の位置が崩れていた。そのため、表 A-1 からは、ドキュメントとファイルの対応だけを取った。成熟度の値は、5.3.4 の承認するファイルと、附属書 Q のレビューごとの内容から選択した。

## 略語

次の略語の元の用語は、PCB の表の「略語」にある。

- SRR から ORR までのレビュー
- ISO、IEC、IEEE
- ECSS、NASA

CAD の表で追加した略語は、CAD の表の「略語」にある。この表で追加する略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| RB、TS、DDF、DJF、MGT、MF、OP | ECSS の成果物のファイル。要求のベースライン（Requirements Baseline）、技術仕様（Technical Specification）、設計定義（Design Definition File）、設計正当化（Design Justification File）、管理（Management File）、保守（Maintenance File）、運用（Operational） |
| PAF | ECSS-Q-ST-80C の品質保証のファイル（Product Assurance File） |
| SUM | ソフトウェアのユーザーマニュアル（Software User Manual） |
| DRL | ECSS の、作成するドキュメントの一覧（Document Requirements List） |
| SWRR、DDR | PDR と CDR の一部を先に行うレビュー（Software Requirements Review、Detailed Design Review） |
| IRD | インターフェース要求ドキュメント（Interface Requirements Document） |
| SRS | ソフトウェア要求仕様（Software Requirements Specification） |
| ICD | ソフトウェアのインターフェース管理ドキュメント（Interface Control Document） |
| SDD | ソフトウェア設計ドキュメント（Software Design Document） |
| SValP、SUITP、SVS | 妥当性確認の計画（Software Validation Plan）、単体と結合の試験計画（Software Unit and Integration Test Plan）、妥当性確認の仕様（Software Validation Specification） |
| SVR | 検証報告書（Software Verification Report） |
| JUnit XML、LCOV、SARIF | 試験の結果、網羅率、診断の共通の形式（[languages.md](languages.md)） |
| OBP | ISO の Online Browsing Platform |

## 成果物の表

| 記号 | 成果物 | 15289 の型 | 工程 | SRR | PDR | CDR | QR | AR | ORR | 根拠 |
|---|---|---|---|---|---|---|---|---|---|---|
| SYRS | 要求仕様 | 仕様 | システム要求の定義 | Baseline | Updated | Updated | Final | なし | なし | ISO/IEC/IEEE 29148 9.5（無料）、ISO/IEC/IEEE 29148 5.2.5（無料）、ISO/IEC/IEEE 15289 10.60（無料）、ISO/IEC/IEEE 15288 6.4.3（無料）、ISO/IEC/IEEE 15289 8.3（知識）、NASA SP-2016-6105 表 3.0-1（本文） |
| SDP | 開発の計画 | 計画 | プロジェクトの計画 | Baseline | Updated | Updated | なし | なし | なし | ISO/IEC/IEEE 15289 10.16（無料）、ISO/IEC/IEEE 15288 6.3.1（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ECSS-E-ST-40C 表 A-1（本文）、NASA SP-2016-6105 表 3.0-1（本文） |
| REVP | レビューの計画 | 計画 | プロジェクトの評価と制御 | Baseline | Updated | なし | なし | なし | なし | ISO/IEC/IEEE 15289 7.3（無料）、ISO/IEC/IEEE 15288 6.3.2（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ECSS-E-ST-40C 表 A-1（本文） |
| VERP | 検証の計画 | 計画 | 検証 | Preliminary | Baseline | Updated | なし | なし | なし | ISO/IEC/IEEE 15289 10.72（無料）、ISO/IEC/IEEE 15288 6.4.9（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ECSS-E-ST-40C 表 A-1（本文）、NASA SP-2016-6105 表 3.0-1（本文） |
| ARCH | システムの構造と参照指定の表 | 記述 | システムのアーキテクチャーの定義 | なし | Baseline | Updated | なし | なし | なし | ISO/IEC/IEEE 15289 10.58（無料）、ISO/IEC/IEEE 15288 6.4.4（無料）、ISO/IEC/IEEE 15289 8.3（知識）、IEC 81346-1 5（無料）、IEC 81346-1 6（無料）、IEC 81346-2 4（無料）、IEC 81346-2 5（無料）、NASA SP-2016-6105 表 3.0-1（本文） |
| IRD | インターフェース要求ドキュメント | 仕様 | 利害関係者の要求の定義 | Baseline | なし | なし | Updated | Final | なし | ECSS-E-ST-40C 5.3.4.1（本文）、ECSS-E-ST-40C 5.3.4.4（本文）、ECSS-E-ST-40C 表 A-1（本文）、ECSS-E-ST-40C 表 Q-1（本文）、ISO/IEC/IEEE 12207 6.4.2（無料）、ISO/IEC/IEEE 15289 7.8（無料）、ISO/IEC/IEEE 15289 8.4（知識） |
| SRS | ソフトウェア要求仕様 | 仕様 | システムとソフトウェアの要求の定義 | なし | Baseline | なし | Updated | Final | なし | ECSS-E-ST-40C 5.3.4.2（本文）、ECSS-E-ST-40C 表 A-1（本文）、ECSS-E-ST-40C 表 Q-2（本文）、ISO/IEC/IEEE 12207 6.4.3（無料）、ISO/IEC/IEEE 15289 7.8（無料）、ISO/IEC/IEEE 15289 8.4（知識） |
| ICD | ソフトウェアのインターフェース管理ドキュメント | 仕様 | アーキテクチャーの定義 | なし | Baseline | なし | Updated | Final | なし | ECSS-E-ST-40C 5.3.4.2（本文）、ECSS-E-ST-40C 表 A-1（本文）、ECSS-E-ST-40C 表 Q-3（本文）、ISO/IEC/IEEE 12207 6.4.4（無料）、ISO/IEC/IEEE 15289 7.8（無料）、ISO/IEC/IEEE 15289 8.4（知識） |
| SDD | ソフトウェア設計ドキュメント | 記述 | 設計の定義 | なし | Preliminary | Baseline | Updated | Final | なし | ECSS-E-ST-40C 5.3.4.2（本文）、ECSS-E-ST-40C 5.3.4.3（本文）、ECSS-E-ST-40C 表 A-1（本文）、ISO/IEC/IEEE 12207 6.4.5（無料）、ISO/IEC/IEEE 15289 10.15（無料）、ISO/IEC/IEEE 15289 8.4（知識） |
| SRC | ソースコード | 記述 | 実装 | なし | なし | Baseline | Updated | Final | なし | ECSS-E-ST-40C 5.3.4.3（本文）、ECSS-E-ST-40C 表 A-1（本文）、ISO/IEC/IEEE 12207 6.4.7（無料）、ISO/IEC/IEEE 15289 8.4（知識） |
| SVALP | 妥当性確認の計画 | 計画 | 妥当性確認 | なし | Baseline | Updated | Updated | Final | なし | ECSS-E-ST-40C 5.3.4.2（本文）、ECSS-E-ST-40C 表 A-1（本文）、ECSS-E-ST-40C 表 Q-3（本文）、ISO/IEC/IEEE 12207 6.4.11（無料）、ISO/IEC/IEEE 15289 7.3（無料）、ISO/IEC/IEEE 15289 8.4（知識） |
| TSTP | 単体と結合の試験計画 | 計画 | 統合 | なし | Preliminary | Baseline | Updated | Final | なし | ECSS-E-ST-40C 5.3.4.2（本文）、ECSS-E-ST-40C 5.3.4.3（本文）、ECSS-E-ST-40C 表 A-1（本文）、ISO/IEC/IEEE 12207 6.4.8（無料）、ISO/IEC/IEEE 15289 7.3（無料）、ISO/IEC/IEEE 15289 8.4（知識） |
| SVS | 妥当性確認の仕様 | 仕様 | 妥当性確認 | なし | なし | Baseline | Updated | Final | なし | ECSS-E-ST-40C 5.3.4.3（本文）、ECSS-E-ST-40C 5.3.4.4（本文）、ECSS-E-ST-40C 表 A-1（本文）、ISO/IEC/IEEE 12207 6.4.11（無料）、ISO/IEC/IEEE 15289 7.8（無料）、ISO/IEC/IEEE 15289 8.4（知識） |
| TSTR | 試験の報告（単体、結合、妥当性確認。JUnit XML と qmd） | 報告 | 検証 | なし | なし | Baseline | Updated | Final | なし | ECSS-E-ST-40C 5.3.4.3（本文）、ECSS-E-ST-40C 表 A-1（本文）、ISO/IEC/IEEE 12207 6.4.9（無料）、ISO/IEC/IEEE 15289 7.6（無料）、ISO/IEC/IEEE 15289 8.4（知識） |
| COV | 網羅率の検証の報告（LCOV と qmd） | 報告 | 検証 | なし | なし | Baseline | Updated | Final | なし | ECSS-E-ST-40C 5.8.3.5b（本文）、ECSS-E-ST-40C 5.8.3.5c（本文）、ECSS-E-ST-40C 5.8.3.5d（本文）、ISO/IEC/IEEE 12207 6.4.9（無料）、ISO/IEC/IEEE 15289 7.6（無料）、ISO/IEC/IEEE 15289 8.4（知識） |
| TRC | トレース行列 | 記録 | 検証 | なし | Baseline | Baseline | Baseline | Baseline | なし | ECSS-E-ST-40C 5.8.3.2（本文）、ECSS-E-ST-40C 5.8.3.3（本文）、ECSS-E-ST-40C 5.8.3.5a（本文）、ISO/IEC/IEEE 12207 6.4.9（無料）、ISO/IEC/IEEE 15289 9.2（無料）、ISO/IEC/IEEE 15289 8.4（知識） |
| SAN | 静的解析、型の検査、複雑度、証明の結果（SARIF） | 記録 | 検証 | なし | なし | Baseline | Baseline | Baseline | なし | ECSS-E-ST-40C 5.8.3.5a（本文）、ISO/IEC 5055 全体（知識）、ISO/IEC/IEEE 12207 6.4.9（無料）、ISO/IEC/IEEE 15289 9.2（無料）、ISO/IEC/IEEE 15289 8.4（知識） |
| CRIT | 重要度の分類の記録 | 記録 | 品質保証 | Baseline | Baseline | Baseline | Baseline | Baseline | なし | ECSS-Q-ST-80C 6.2.2.1（本文）、ECSS-Q-ST-80C 6.2.2.2（本文）、ECSS-Q-ST-80C 6.2.2.6（本文）、ECSS-Q-ST-80C 6.2.2.10（本文）、ECSS-E-ST-40C 表 A-1（本文）、ISO/IEC/IEEE 12207 6.3.8（無料）、ISO/IEC/IEEE 15289 9.2（無料）、ISO/IEC/IEEE 15289 8.4（知識） |
| OPS | 運用の支援の計画と、運用の試験の結果 | 計画 | 運用 | なし | なし | なし | なし | なし | Baseline | ECSS-E-ST-40C 5.9（本文）、ECSS-E-ST-40C 表 A-1（本文）、ISO/IEC/IEEE 12207 6.4.12（無料）、ISO/IEC/IEEE 15289 7.3（無料）、ISO/IEC/IEEE 15289 8.4（知識） |
| VERR | 検証の報告 | 報告 | 検証 | Initial | Preliminary | Preliminary | Baseline | Updated | Final | ISO/IEC/IEEE 15289 10.74（無料）、ISO/IEC/IEEE 15288 6.4.9（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ECSS-E-ST-40C 表 A-1（本文）、NASA SP-2016-6105 表 3.0-1（本文） |
| ACCP | 受入れの計画 | 計画 | 移行 | なし | なし | なし | Baseline | Final | なし | ISO/IEC/IEEE 15289 10.2（無料）、ISO/IEC/IEEE 15288 6.4.10（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ECSS-E-ST-40C 表 A-1（本文） |
| USRD | 取扱説明書 | 記述 | 運用 | なし | なし | Preliminary | Baseline | Updated | Final | ISO/IEC/IEEE 15289 10.67（無料）、ISO/IEC/IEEE 15288 6.4.12（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ECSS-E-ST-40C 表 A-1（本文）、NASA SP-2016-6105 表 3.0-1（本文） |
| MNTP | 保守の計画 | 計画 | 保守 | なし | なし | なし | Preliminary | Baseline | Final | ISO/IEC/IEEE 15289 10.31（無料）、ISO/IEC/IEEE 15288 6.4.13（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ECSS-E-ST-40C 表 A-1（本文） |
| DOCL | ドキュメントの一覧 | 記録 | 情報管理 | Baseline | Baseline | Baseline | Baseline | Baseline | なし | ISO 29845 4.7.2（無料）、ISO/IEC/IEEE 15289 6.4（無料）、ISO/IEC/IEEE 15289 9.2（無料）、ISO/IEC/IEEE 15288 6.3.6（無料）、ISO/IEC/IEEE 15289 8.3（知識） |
| HDR | 各ドキュメントのヘッダー | 記録 | 情報管理 | Baseline | Baseline | Baseline | Baseline | Baseline | なし | ISO 7200 5（無料）、ISO 7200 5.3.8（無料）、ISO 16792 5.4（無料）、ISO/IEC/IEEE 15289 9.2（無料）、ISO/IEC/IEEE 15288 6.3.6（無料）、ISO/IEC/IEEE 15289 8.3（知識） |

## レビューと成熟度を選択した理由

共通の 11 行の値と根拠は、CAD の表と同じである。理由と、要求の内容と本文で確認する点は、CAD の表か PCB の表で同じ記号を有する行にある。共通の行のうち、次の 2 行は ECSS-E-ST-40C の 5.3.4 とも合う。

- USRD：ECSS のユーザーマニュアル（SUM）は DDF に入り、CDR はユーザーマニュアルを確認する（5.3.4.3）。USRD は CDR で Preliminary である。
- MNTP：ECSS の保守の計画は MF に入り、QR と AR は MF を承認する（5.3.4.4、5.3.4.5）。MNTP は QR で Preliminary、AR で Baseline である。

ARCH は、システムの構造の行である。ソフトウェアの構造は、SDD に記載する。ARCH の参照指定の表は、ソフトウェアの成果物では空でもよい（仮説）。

Software の 14 行は、成果物のファイルを承認するレビューにだけ値を有する（[formalization.md](formalization.md)「工程と成果物」）。その上で、承認したときの版の段階を、次の表の理由で選択した。QR では、CDR の後の変更を反映した版を Updated に、AR では引き渡す版を Final にした。この二つは、CAD の表と同じ決定の方法で、知識で決定した。15289 の型が記録の 3 行（TRC、SAN、CRIT）は、「成熟度」の節の記録の行の決定の方法による。

| 記号 | 選択した理由 | 確認する点 |
|---|---|---|
| IRD | IRD は RB に入る。RB は、SRR、QR、AR で承認する（5.3.4.1、5.3.4.4、5.3.4.5）。SRR では、要求のベースラインとして Baseline にした。表 Q-1 は、SRR の内容に外部のインターフェースの要求を挙げる | 附属書 C の内容 |
| SRS | SRS は TS に入る。TS は、PDR で承認する（5.3.4.2）。表 Q-2 は、PDR の内容に、機能と性能の仕様とトレースの行列を挙げる | 附属書 D の内容 |
| ICD | ICD は TS に入る。5.3.4.2 は、PDR で技術仕様とインターフェースを承認するとする。そのため、PDR で Baseline にした。表 Q-3 は、PDR の内容に、外部のインターフェースの予備の設計も挙げる | CDR で詳細設計に合わせて ICD を修正するか |
| SDD | SDD は DDF に入る。PDR は構造を、CDR は詳細設計を承認する（5.3.4.2、5.3.4.3）。そのため、PDR で Preliminary に、CDR で Baseline にした | 附属書 F の内容 |
| SRC | コードは DDF に入り、CDR がコードを確認する（5.3.4.3）。CDR の前にはコードがないので、PDR は「なし」にした | ORR で、5.9 が運用に提出するソフトウェア製品を求めるか |
| SVALP | 妥当性確認の計画は DJF に入る。PDR は、検証と妥当性確認の計画を確認する（5.3.4.2） | 附属書 J の内容 |
| TSTP | 試験計画は DJF に入る。PDR は検証と妥当性確認の計画を確認する（5.3.4.2）。CDR は単体試験と結合の完全さを確認する（5.3.4.3）。そのため、PDR で Preliminary に、CDR で Baseline にした | 附属書 K の内容 |
| SVS | 妥当性確認の仕様は DJF に入る。CDR は技術仕様に対する妥当性確認を確認する（5.3.4.3）。QR は要求のベースラインに対する妥当性確認を完了したことを確認する（5.3.4.4）。CDR で Baseline に、QR で Updated にした | QR で RB に対する仕様を別の行にするか |
| TSTR | 試験の報告は DJF に入る。CDR は、単体試験と結合と妥当性確認の完全さを確認する（5.3.4.3） | なし |
| COV | 網羅率の検証の報告は DJF に入り、CDR、QR、AR に提出する（5.8.3.5b〜d）。COV の成熟度は、この 3 回のレビューで、それぞれ Baseline、Updated、Final である | 分類 C と D の網羅率を、成果物が評価の前に記載したか（決定 42） |
| TRC | トレース行列は DJF に入る。要求と基本設計の行列は PDR に、コードと単体試験の行列は CDR に提出する（5.8.3.2〜5.8.3.6）。そのため、PDR から新しい版の記録を作成する | コードの部分の粒度 |
| SAN | コードの検証の報告は DJF に入り、CDR に提出する（5.8.3.5a）。静的解析、型の検査、複雑度、証明の結果は、この報告の証拠である（仮説） | 静的解析の指摘の数のしきい値の出典 |
| CRIT | 分類の記録は、ECSS-Q-ST-80C の PAF に入る。PAF は全てのレビューで承認する（仮説。formalization.md「工程と成果物」）。製品の分類は SRR と PDR で、コンポーネントの分類は PDR で決定する（ECSS-Q-ST-80C 6.2.2.1、6.2.2.2）。各マイルストーンで分類を確認する（6.2.2.6）。そのため、SRR から AR までの各レビューで、新しい版の記録を作成する。分類の案はライターが記載し、人間が承認する（決定 45） | 干渉の関係を作成する解析の方法（6.2.2.3b は、供給者と顧客の合意で決定するとする） |
| OPS | 運用の支援の計画と運用の試験の結果は OP に入り、ORR で出力する（5.9） | ORR の前に AR で予備の版を求めるか |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-24 | 最初の版 |
| 2026-11-25 | 記録の行の成熟度を、規則 WD-17 に合う決定の方法（Baseline と「なし」だけ）に統一した。根拠の水準と、規則の表の水準の関係を記載した |
