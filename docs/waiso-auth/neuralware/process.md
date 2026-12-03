# Neuralware の工程と成果物の表

## 範囲

waiso-for-neuralware は、ニューラルウェアの成果物を規格に沿って審査するプロファイルである（[README.md](README.md)）。このファイルの「成果物の表」の節は、Neuralware の成果物と、各レビューで成果物に求める成熟度を規定する（[formalization.md](formalization.md)「工程と成果物」）。WASo-JP harness の管理システムは、成果物の表を参照し、工程のモデルに登録する。そして、各成果物が各レビューを通れるかを判定する。読み手は、成果物を作成するエージェントと、工程を実行する人間である。

$\Pi_{\text{NW}}$ は $\Pi_{\text{SW}}$ の上に作成する（決定 38）。そのため、表は、Software の表（[software/process.md](../software/process.md)）の 25 行を全て引き継ぎ、Neuralware の成果物の 11 行を追加した 36 行からなる。

- 25 行は、Software の表の行と同じ成果物である。値と根拠も、Software の表と同じにした。
- 11 行は、Neuralware の成果物である。[formalization.md](formalization.md)「成果物の形式と型」の 11 個の型に、1 行ずつ当たる。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization.md](formalization.md) | 工程の列 $\Phi_{\text{NW}}$、AI の 3 工程を承認するレビュー、成果物の型 |
| [software/process.md](../software/process.md) | 引き継ぐ 25 行の値と理由、表の読み方、略語 |
| [software/formalization.md](../software/formalization.md) | 各レビューで承認するファイル $\mathrm{appr}(k)$ |
| [neuralware-standards](../survey/neuralware-standards.md) | ISO/IEC 5338 の工程と、成果物の項目の調査 |
| [decisions.md](../decisions.md) | 決定 38、40、42 |
| [README.md](README.md) | このディレクトリーのファイルの一覧 |

## 表の読み方

次の 4 個は、Software の表の「表の読み方」と同じである。

- 列
- レビュー
- 成熟度の値
- 根拠の水準

「工程」の列の工程は、行によって次の規格の工程である。

- Software の表から引き継ぐ行：ISO/IEC/IEEE 15288 か 12207:2026 の工程
- Neuralware の行のうち、AI の 3 工程の行：ISO/IEC 5338 の工程。番号は、5338 の例の目次による（[neuralware-standards](../survey/neuralware-standards.md)「ソフトウェアの工程との関係」）
- Neuralware のほかの行：ISO/IEC/IEEE 15288 か 12207:2026 の工程。5338 は、同じ名前の工程を有する

Neuralware の行は、Software の行と同じく、成果物のファイルを承認するレビューにだけ値を有する。各成果物を追加する ECSS のファイルは、「レビューと成熟度を選択した理由」の表に記載する。Neuralware の行の根拠では、次の資料も「規格 箇条（水準）」の形で記載する。

- 規則 (EU) 2024/1689（AI 法）：本文を参照した箇条は、附属書 IV、VI、XI と、第 9、12、15、43 条である
- ISO/IEC 42001 の附属書 B：米国国立標準技術研究所（NIST）の対応表で、箇条の番号と題名を確認した。水準は「無料」である
- Mitchell ら 2019：本文を参照した
- Gebru ら：本文を参照した
- AI セーフティ・インスティテュート（AISI）のレッドチーミング手法ガイド：本文を参照した

## 略語

略語の元の用語は、Software の表の「略語」と、[formalization.md](formalization.md) の「略語」にある。このファイルで追加する略語は、次の表のとおりである。

| 略語 | 元の用語 |
|---|---|
| AISI | AI セーフティ・インスティテュート |
| NIST | 米国国立標準技術研究所（National Institute of Standards and Technology） |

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
| KNOW | 獲得した知識の記述 | 記述 | 知識獲得 | なし | Baseline | なし | Updated | Final | なし | ISO/IEC 5338 6.4.7（無料）、ECSS-E-ST-40C 5.3.4.2（本文）、ECSS-E-ST-40C 5.3.4.4（本文）、ISO/IEC/IEEE 15289 8.4（知識） |
| DATR | データの記録 | 記述 | AI データエンジニアリング | なし | Baseline | Updated | Updated | Final | なし | ISO/IEC 5338 6.4.8（無料）、Gebru ら 全体（本文）、ECSS-E-ST-40C 5.3.4.2（本文）、ECSS-E-ST-40C 5.3.4.3（本文）、ISO/IEC/IEEE 15289 8.4（知識） |
| MODL | モデル（ONNX、NNEF、NIR） | 記述 | 実装 | なし | なし | Baseline | Updated | Final | なし | ISO/IEC/IEEE 12207 6.4.7（無料）、ISO/IEC 42001 B.6.2.3（無料）、ECSS-E-ST-40C 5.3.4.3（本文）、ISO/IEC/IEEE 15289 8.4（知識） |
| MCRD | モデルカード | 記述 | 実装 | なし | なし | Preliminary | Baseline | Final | なし | Mitchell ら 2019 全体（本文）、ISO/IEC 42001 B.6.2.7（無料）、ISO/IEC/IEEE 12207 6.4.7（無料）、ECSS-E-ST-40C 5.3.4.3（本文）、ISO/IEC/IEEE 15289 8.4（知識） |
| EVLR | モデルの評価の報告書 | 報告 | 検証 | なし | なし | Baseline | Updated | Final | なし | 規則 (EU) 2024/1689 附属書 IV 2(g)（本文）、規則 (EU) 2024/1689 第 9 条 8 項（本文）、ISO/IEC TS 4213 3.2（無料）、ISO/IEC 42001 B.6.2.4（無料）、ISO/IEC/IEEE 12207 6.4.9（無料）、ECSS-E-ST-40C 5.3.4.3（本文）、ISO/IEC/IEEE 15289 8.4（知識） |
| EVLG | 評価の記録（JSON） | 記録 | 検証 | なし | なし | Baseline | なし | なし | なし | 規則 (EU) 2024/1689 附属書 IV 2(g)（本文）、ISO/IEC 42001 B.6.2.4（無料）、ISO/IEC/IEEE 12207 6.4.9（無料）、ECSS-E-ST-40C 5.3.4.3（本文）、ISO/IEC/IEEE 15289 8.4（知識） |
| REDR | レッドチーミングの報告書 | 報告 | 検証 | なし | なし | Preliminary | Baseline | Final | なし | AISI レッドチーミング手法ガイド 別添 2（本文）、規則 (EU) 2024/1689 附属書 XI（本文）、ISO/IEC/IEEE 12207 6.4.9（無料）、ECSS-E-ST-40C 5.3.4.4（本文）、ISO/IEC/IEEE 15289 8.4（知識） |
| RISK | リスク管理の記述 | 記述 | リスク管理 | Preliminary | Baseline | Updated | Updated | Updated | Updated | 規則 (EU) 2024/1689 第 9 条（本文）、ISO/IEC 23894 全体（知識）、ISO/IEC/IEEE 15288 6.3.4（無料）、ISO/IEC/IEEE 15289 8.3（知識） |
| IMPA | 影響評価 | 報告 | リスク管理 | Preliminary | Baseline | なし | Updated | Final | なし | ISO/IEC 42005 6.2〜6.9（無料）、ISO/IEC/IEEE 15288 6.3.4（無料）、ISO/IEC/IEEE 15289 8.3（知識） |
| TDOC | 技術ドキュメント | 記述 | 情報管理 | なし | Preliminary | なし | Baseline | Final | なし | 規則 (EU) 2024/1689 附属書 IV（本文）、規則 (EU) 2024/1689 附属書 VI（本文）、規則 (EU) 2024/1689 附属書 XI（本文）、ISO/IEC 42001 B.6.2.7（無料）、ISO/IEC/IEEE 15288 6.3.6（無料）、ISO/IEC/IEEE 15289 8.3（知識） |
| CVAL | 継続的妥当性確認の記録 | 記録 | 継続的妥当性確認 | なし | なし | なし | なし | なし | Baseline | ISO/IEC 5338 6.4.14（無料）、ISO/IEC 42001 B.6.2.6（無料）、ECSS-E-ST-40C 5.9（本文）、ISO/IEC/IEEE 15289 8.4（知識） |

## レビューと成熟度を選択した理由

引き継ぐ 25 行の理由と確認する点は、Software の表の同じ記号の行にある。引き継ぐ行のうち、15289 の型が記録の 5 行（TRC、SAN、CRIT、DOCL、HDR）の値は、[software/process.md](../software/process.md)「成熟度」の記録の行の決定の方法による。記録は、作成した後に内容を変えない（規則 WD-17。[document-items.md](../../waiso/rules/document-items.md)）。そのため、記録の行は Baseline と「なし」だけを有する。Baseline を記載した列では、そのレビューのために、新しい版の記録を別のファイルとして作成する。Neuralware の記録の行（EVLG、CVAL）も、同じ決定の方法による。Neuralware の 11 行の値は、次の二つの条件から選択した。

- 成果物を追加する ECSS のファイル $\mathrm{file}(\delta)$ を承認するレビューにだけ、値を置く（[formalization.md](formalization.md)「工程と成果物」）。ファイルは、成果物の内容に近い ECSS のファイルを選択した（仮説）。リスク管理の記述と影響評価は、品質保証のファイル（PAF）に追加した。PAF は、全てのレビューで承認する（仮説。[software/formalization.md](../software/formalization.md)「工程と成果物」）。
- AI の 3 工程の成果物は、決定 40 のレビューで Baseline にする。

QR で Updated、AR で Final にする決定の方法は、Software の表と同じで、知識で決定した。

| 記号 | ファイル | 選択した理由 | 確認する点 |
|---|---|---|---|
| KNOW | TS | 知識獲得の成果物は、PDR で承認する（決定 40）。ドメインの知識は、技術仕様の要求の根拠になる。そこで、PDR で承認する TS に追加した | 5338 の 6.4.7 の成果物 |
| DATR | DDF | AI データエンジニアリングの成果物は、PDR で承認する（決定 40）。データは、モデルの設計の一部である。そこで、PDR、CDR、QR、AR で承認する DDF に追加した。CDR では、訓練に使用したデータに合わせて Updated にした | ISO/IEC 5259 の各部が求めるデータの品質の記録 |
| MODL | DDF | モデルは、ソースコード（SRC）と同じく DDF に追加した。CDR の前にはモデルがないので、PDR は「なし」にした | 訓練の途中のモデルを、別の行にするか |
| MCRD | DDF | モデルカードは、評価の結果の節を有する（Mitchell ら 2019）。CDR の評価の報告書（EVLR）は、しきい値と、CDR までの評価の結果を有する。QR は、検証と妥当性確認を完了したことを確認する（ECSS-E-ST-40C 5.3.4.4）。そこで、CDR では Preliminary にし、QR で、検証を完了した結果を記載した版を Baseline にした | Hugging Face のモデルカードの欄の扱い |
| EVLR、EVLG | DJF | 評価の報告書と記録は、試験の報告（TSTR）と同じく DJF に追加した。しきい値は、評価の前に記載する（決定 42）。そのため、しきい値は CDR の Baseline の版にある。評価の記録は、評価ごとに作成する JSON のファイルで、作成した後に内容を変えない。QR と AR で評価を再実行したときは、別の新しいファイルを作成する（仮説）。新しいファイルも、作成したときの版が Baseline である。QR と AR で評価を再実行するかは、評価の結果で決定される。そのため、EVLG の行は、最初に評価の記録を承認する CDR だけに値を有する | 評価を CDR の前に開始するとき、しきい値を記載した版を別に承認するか |
| REDR | DJF | レッドチーミングは、引き渡す前のモデルに行う（仮説）。そこで、CDR で Preliminary に、QR で Baseline にした | AISI の評価観点ガイドの 3 フェーズとの対応 |
| RISK | PAF | AI 法の第 9 条は、リスク管理をライフサイクル全体で続けることを求める。そこで、SRR で Preliminary に、PDR で Baseline にし、後の全てのレビューで Updated にした。継続的妥当性確認は、運用の後もリスク管理の記述を更新する。そのため、Final にしない（仮説） | ISO/IEC 23894 が求める項目 |
| IMPA | PAF | ISO/IEC 42005 の影響評価は、配備の環境と関係者を範囲に含む。SRR では、影響評価の範囲を記載した版を Preliminary にした。PDR では、影響評価を Baseline にした。AR で、配備の前の版を Final にした（仮説） | 運用の後の変更で、影響評価を再実行する条件 |
| TDOC | MGT | AI 法の附属書 VI が規定する内部管理の手順では、提供者が技術ドキュメントを調査する。この手順は、提出の前の審査に該当する。そこで、QR で Baseline に、AR で Final にした | 附属書 IV の項目のうち、PDR で記載できる項目 |
| CVAL | OP | 継続的妥当性確認の成果物は、ORR で承認する（決定 40）。ORR は、OP と PAF を承認する。PAF を承認することは、仮説である。継続的妥当性確認の記録は運用の記録なので、OP に追加した | ORR の後の記録を、管理システムでどう扱うか |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-25 | 最初の版 |
| 2026-11-25 | 記録の行の成熟度を、規則 WD-17 に合う決定の方法（Baseline と「なし」だけ）に統一した。根拠の水準と、規則の表の水準の関係を記載した。Neuralware では、成熟度と根拠の水準の決定の方法を Software の表から引き継ぐ |
