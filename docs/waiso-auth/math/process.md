# Math の工程と成果物の表

## 範囲

このファイルは、プロファイル Math の成果物の表 $\Delta_{\text{Math}}$ と、各レビューで求める成熟度 $\mu^{*}(\delta, k)$ を規定する（[formalization.md](formalization.md)「工程と成果物」）。WASo-JP harness の管理システムは、この表を参照し、工程のモデル waiso-math に登録する（仮説）。読み手は、成果物を作成するエージェントと、工程を実行する人間である。

表の形は、Software の表（[software/process.md](../software/process.md)）と Docs の表（[documentation/process.md](../documentation/process.md)）と同じである。レビューの列は、$\Phi_{\text{Math}} = \Phi_{\text{SW}} = \Phi_6$ の 6 列である。$\Delta_{\text{Math}}$ は 21 行からなる。

- 13 行は、software/process.md の行を使用する。この表には、その行を写さない（節「Software の表の行」）。
- 8 行は、Math の成果物 $\Delta'_{\text{Math}}$ である（節「成果物の表」）。

Math の成果物は解析の報告書を含まないので、$\nu(\delta, k) = 0$ である（formalization.md「工程と成果物」）。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization.md](formalization.md) | $\Delta_{\text{Math}}$ の式、型と $g(y)$、各行を追加するファイル $\mathrm{file}(\delta)$ |
| [design.md](design.md) | 表を登録する関数と、定理の文の承認の画面 |
| [software/process.md](../software/process.md) | 表の読み方、共通の 11 行、SRC と SAN の行 |
| [decisions/docs-management-math.md](../decisions/docs-management-math.md) | 決定 54 |
| [ECSS-E-ST-40C Rev.1](../../sources/standards/process/ecss-2025-e-st-40c-rev1-software.txt) | 5.3.4 の各レビューで承認するファイル |
| [15289 の目次](../../sources/standards/process/iso-iec-ieee/iso-iec-ieee-2019-15289-information-items-contents.md) | 汎用の型の箇条の番号と題名 |

## 略語

略語の元の用語は、formalization.md「Glossary」と software/process.md「略語」にある。表の「記号」の列の値は、成果物の記号である。記号の元の名前は、同じ行の「成果物」の列にある。

## 表の読み方

列、レビュー、成熟度、根拠の水準は、software/process.md「表の読み方」と同じである。「工程」の列は、ISO/IEC/IEEE 12207:2026 の工程である。「なし」は、そのレビューで新しい成熟度を求めないことを表す。THM と NUM の行は、15289 の型が記録である。この表では、software/process.md「成熟度」と同じく、記録の行の値を Baseline と「なし」だけで記載する。

Math の 8 行の成果物は、ECSS-E-ST-40C の表 A-1 にない。そこで、各行を追加するファイル $\mathrm{file}(\delta)$ は、formalization.md「工程と成果物」の表で決定した（仮説）。値を有する列は、$\mathrm{file}(\delta)$ を承認するレビューの列だけである。各レビューで承認するファイルは、ECSS-E-ST-40C の 5.3.4 の本文で確認した。

| ファイル | 承認するレビュー（ECSS-E-ST-40C の箇条） |
|---|---|
| TS | PDR（5.3.4.2）、QR（5.3.4.4）、AR（5.3.4.5） |
| DDF | PDR（5.3.4.2）、CDR（5.3.4.3）、QR（5.3.4.4）、AR（5.3.4.5） |
| DJF | PDR（5.3.4.2）、CDR（5.3.4.3）、QR（5.3.4.4）、AR（5.3.4.5） |

SRR は RB だけを、ORR は OP だけを承認する（software/process.md「レビュー」）。そのため、Math の 8 行は、SRR と ORR の列で値を有しない。

## Software の表の行

次の 13 行の値と根拠は、software/process.md の同じ記号の行のとおりである。この表には写さない。software/process.md の行が変わると、Math の表の行も変わる。

| 記号 | 使用する理由 |
|---|---|
| SYRS、SDP、REVP、VERP、ARCH、VERR、ACCP、USRD、MNTP、DOCL、HDR | PCB、CAD、Software の表に共通の 11 行である。$\Delta_{\text{Math}}$ は、共通の 11 行 $\Delta_{\mathrm{com}}$ を含む（formalization.md「工程と成果物」） |
| SRC | 形式の証明を記載した .lean のファイルは、Software の型「ソースコード」を有する（formalization.md「Software との関係」） |
| SAN | Lean の証明の検査 sw-proof は、結果を SARIF で記載する。SAN は、証明の結果の SARIF を含む（software/process.md「成果物の表」） |

## 成果物の表

| 記号 | 成果物 | 15289 の型 | 工程 | SRR | PDR | CDR | QR | AR | ORR | 根拠 |
|---|---|---|---|---|---|---|---|---|---|---|
| FRM | 定式化のドキュメント | 記述 | 設計の定義 | なし | Preliminary | Baseline | Updated | Final | なし | ECSS-E-ST-40C 5.3.4.2（本文）、ECSS-E-ST-40C 5.3.4.3（本文）、ECSS-E-ST-40C 5.3.4.4（本文）、ECSS-E-ST-40C 5.3.4.5（本文）、ISO/IEC/IEEE 12207 6.4.5（無料）、ISO/IEC/IEEE 15289 7.2（無料）、ISO/IEC/IEEE 15289 8.4（知識） |
| SYM | 記号表 | 記述 | 設計の定義 | なし | Preliminary | Baseline | Updated | Final | なし | ECSS-E-ST-40C 5.3.4.2（本文）、ECSS-E-ST-40C 5.3.4.3（本文）、ECSS-E-ST-40C 5.3.4.4（本文）、ECSS-E-ST-40C 5.3.4.5（本文）、ISO/IEC/IEEE 12207 6.4.5（無料）、ISO/IEC/IEEE 15289 7.2（無料）、ISO/IEC/IEEE 15289 8.4（知識） |
| ZSP | Z 仕様 | 仕様 | システムとソフトウェアの要求の定義 | なし | Baseline | なし | Updated | Final | なし | ECSS-E-ST-40C 5.3.4.2（本文）、ECSS-E-ST-40C 5.3.4.4（本文）、ECSS-E-ST-40C 5.3.4.5（本文）、ISO/IEC/IEEE 12207 6.4.3（無料）、ISO/IEC/IEEE 15289 7.8（無料）、ISO/IEC/IEEE 15289 8.4（知識） |
| GRM | 文法 | 仕様 | システムとソフトウェアの要求の定義 | なし | Baseline | なし | Updated | Final | なし | ECSS-E-ST-40C 5.3.4.2（本文）、ECSS-E-ST-40C 5.3.4.4（本文）、ECSS-E-ST-40C 5.3.4.5（本文）、ISO/IEC/IEEE 12207 6.4.3（無料）、ISO/IEC/IEEE 15289 7.8（無料）、ISO/IEC/IEEE 15289 8.4（知識） |
| MML | 数式の MathML | 記述 | 設計の定義 | なし | なし | Baseline | Updated | Final | なし | ECSS-E-ST-40C 5.3.4.2（本文）、ECSS-E-ST-40C 5.3.4.3（本文）、ECSS-E-ST-40C 5.3.4.4（本文）、ECSS-E-ST-40C 5.3.4.5（本文）、ISO/IEC/IEEE 12207 6.4.5（無料）、ISO/IEC/IEEE 15289 7.2（無料）、ISO/IEC/IEEE 15289 8.4（知識） |
| THM | 定理と証明の対応の記録 | 記録 | 検証 | なし | Baseline | Baseline | Baseline | Baseline | なし | ECSS-E-ST-40C 5.3.4.2（本文）、ECSS-E-ST-40C 5.3.4.3（本文）、ECSS-E-ST-40C 5.3.4.4（本文）、ECSS-E-ST-40C 5.3.4.5（本文）、ISO/IEC/IEEE 12207 6.4.9（無料）、ISO/IEC/IEEE 15289 9.2（無料）、ISO/IEC/IEEE 15289 8.4（知識） |
| NUM | 数値計算の記録 | 記録 | 検証 | なし | なし | Baseline | Baseline | Baseline | なし | ECSS-E-ST-40C 5.3.4.3（本文）、ECSS-E-ST-40C 5.3.4.4（本文）、ECSS-E-ST-40C 5.3.4.5（本文）、ISO/IEC/IEEE 12207 6.4.9（無料）、ISO/IEC/IEEE 15289 9.2（無料）、ISO/IEC/IEEE 15289 8.4（知識） |
| UNC | 不確かさの評価 | 報告 | 検証 | なし | なし | Baseline | Updated | Final | なし | ECSS-E-ST-40C 5.3.4.3（本文）、ECSS-E-ST-40C 5.3.4.4（本文）、ECSS-E-ST-40C 5.3.4.5（本文）、ISO/IEC/IEEE 12207 6.4.9（無料）、ISO/IEC/IEEE 15289 7.6（無料）、ISO/IEC/IEEE 15289 8.4（知識） |

## レビューと成熟度を選択した理由

値は、formalization.md「工程と成果物」の表と同じである。この表では、空の欄はない。版の段階は、software/process.md の Software の行と同じ決定の方法で選択した。QR では、CDR の後の変更を反映した版を Updated に、AR では引き渡す版を Final にした。この二つは、Software の表と同じく、知識で決定した。

| 記号 | 選択した理由 | 確認する点 |
|---|---|---|
| FRM、SYM | 二つの成果物は DDF に入る。PDR は構造を、CDR は詳細設計を承認する（5.3.4.2、5.3.4.3）。そのため、SDD の行と同じく、PDR で Preliminary に、CDR で Baseline にした。記号表は、定式化のドキュメントの記号を規定するので、同じ値にした | 詳細設計を CDR の前に固定するとき、DDR（5.3.4.3b）にも出力するか |
| ZSP、GRM | 二つの成果物は TS に入る。TS は、PDR、QR、AR で承認する（5.3.4.2、5.3.4.4、5.3.4.5）。そのため、SRS と ICD の行と同じく、PDR で Baseline にした。CDR は TS を承認しないので、CDR は「なし」にした | 要求を PDR の前に固定するとき、SWRR（5.3.4.2b）にも出力するか |
| MML | MathML は DDF に入る。5.3.4.2 は、PDR の目的に、構造、インターフェース、計画を挙げる。数式の表記は、この目的にない。5.3.4.3 は、CDR の目的に、詳細設計、コード、ユーザーマニュアルを含む DDF を挙げる。MathML は、定式化のドキュメントの数式を表すファイルである。そのため、CDR から値を持たせた。PDR の「なし」は、知識で決定した | なし |
| THM | 対応の記録は DJF に入る。PDR で定理の文を固定し、CDR、QR、AR で証明の結果を記録した新しい版を作成する（formalization.md「工程と成果物」）。人間が定理の文を承認すると、記録が変わる。そのため、organize の P-4 で、THM の行は「要更新」になる（design.md「定理の文の承認の画面」） | PDR の版では、まだ形式の証明がない定理がある。その版を審査すると、math-theorems は no-formal-proof の行を返す。PDR の版の審査で、この行をどう扱うか |
| NUM | 数値計算の記録は DJF に入る。CDR は、技術仕様に対する単体試験、結合、妥当性確認の完全さを確認する（5.3.4.3）。数値計算の記録は、この検証の結果である。そのため、TSTR と COV の行と同じく、CDR から新しい版の記録を作成する | なし |
| UNC | 不確かさの評価は DJF に入る。NUM と同じ理由で、CDR から値を持たせた。報告の行なので、TSTR と COV の行と同じく、CDR で Baseline、QR で Updated、AR で Final にした | なし |

## 確認する点

- waiso_auth/process.py の rows は、1 個のファイルの表だけを参照する。管理システムが「Software の表の行」の 13 行を登録するには、software/process.md の行も参照するコードが必要である。
- design.md「既にあるコードとの接続」の「このファイルは、まだない」の文は、このファイルを記載した後には事実と合わない。design.md の文を修正する必要がある。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
