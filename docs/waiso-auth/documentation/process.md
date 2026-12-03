# Docs の工程と成果物の表

## 範囲

このファイルは、Docs の成果物の表 $\Delta_{\text{Docs}}$ と、各レビューで求める成熟度 $\mu^{*}(\delta, k)$ を規定する。WASo-JP harness の管理システムは、この表を参照し、工程のモデル waiso-docs に登録する（仮説）。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization.md](formalization.md) | $\mathrm{deliv}(\delta)$ と、表を使用する式 |
| [design/process.md](../design/process.md)、[pcb/process.md](../pcb/process.md) | 表の読み方、根拠の水準、共通の 11 行の理由 |
| [decisions.md](../decisions.md) | 決定 39 |

## 略語

| 略語 | 元の用語 |
|---|---|
| PCB、CAD | プリント基板（Printed Circuit Board）、コンピューターによる設計（Computer-Aided Design）の分野 |
| SRR〜ORR | ECSS（欧州宇宙標準化協力機構。European Cooperation for Space Standardization）の 6 回のレビュー（[design/process.md](../design/process.md)「レビュー」） |
| STE | ASD-STE100 が規定する Simplified Technical English |

表の「記号」の列の値は、成果物の記号である。記号の元の名前は、同じ行の「成果物」の列にある。

## 成果物の表

$\Phi_{\text{Docs}} = \Phi_6 = (\text{SRR},\ \text{PDR},\ \text{CDR},\ \text{QR},\ \text{AR},\ \text{ORR})$ である（決定 39）。$\nu(\delta, k) = 0$ である。成果物の表 $\Delta_{\text{Docs}}$ は、PCB、CAD、Design の表と共通の 11 行に、Docs だけの 6 行を追加した 17 行である。表の値は $\mu^{*}(\delta, k)$ である。「なし」は、そのレビューで新しい成熟度を求めないことを表す。列の意味と根拠の水準は、[design/process.md](../design/process.md)「表の読み方」と同じである。根拠の列の水準は、行の成果物と箇条の対応を確認した資料を表す。例えば、15289 の 7.4 の題名は目次で確認したので、水準は無料である。7.4 の内容から立てる規則の水準は、知識である。

| 記号 | 成果物 | 15289 の型 | 15288 の工程 | SRR | PDR | CDR | QR | AR | ORR | 根拠 |
|---|---|---|---|---|---|---|---|---|---|---|
| SYRS | 要求仕様 | 仕様 | システム要求の定義 | Baseline | Updated | Updated | Final | なし | なし | PCB の表と同じ |
| SDP | 開発の計画 | 計画 | プロジェクトの計画 | Baseline | Updated | Updated | なし | なし | なし | 同上 |
| REVP | レビューの計画 | 計画 | プロジェクトの評価と制御 | Baseline | Updated | なし | なし | なし | なし | 同上 |
| VERP | 検証の計画 | 計画 | 検証 | Preliminary | Baseline | Updated | なし | なし | なし | 同上 |
| ARCH | システムの構造と参照指定の表 | 記述 | システムのアーキテクチャーの定義 | なし | Baseline | Updated | なし | なし | なし | 同上 |
| VERR | 検証の報告 | 報告 | 検証 | Initial | Preliminary | Preliminary | Baseline | Updated | Final | 同上 |
| ACCP | 受入れの計画 | 計画 | 移行 | なし | なし | なし | Baseline | Final | なし | 同上。26512（知識） |
| USRD | 取扱説明書 | 記述 | 運用 | なし | なし | Preliminary | Baseline | Updated | Final | 同上。15289 10.67（無料） |
| MNTP | 保守の計画 | 計画 | 保守 | なし | なし | なし | Preliminary | Baseline | Final | 同上 |
| DOCL | ドキュメントの一覧 | 記録 | 情報管理 | Baseline | Baseline | Baseline | Baseline | Baseline | なし | 同上 |
| HDR | 各ドキュメントのヘッダー | 記録 | 情報管理 | Baseline | Baseline | Baseline | Baseline | Baseline | なし | 同上 |
| IMP | 情報管理の計画 | 計画 | 情報管理 | Baseline | Updated | Updated | なし | なし | なし | 15289 10.22（無料）、15288 6.3.6（無料）、26511（知識） |
| STYP | 書き方の方針 | 方針 | 情報管理 | Baseline | Updated | なし | なし | なし | なし | 15289 7.4（無料。目次で題名を確認した。）、STE（本文）、24495-1（知識） |
| IMPR | 情報管理の手順 | 手順 | 情報管理 | Preliminary | Baseline | Updated | なし | なし | なし | 15289 10.23（無料）、15288 6.3.6（無料） |
| REVM | レビューの議事録 | 記録 | プロジェクトの評価と制御 | Baseline | Baseline | Baseline | Baseline | Baseline | Baseline | 15289 10.50（無料）、15288 6.3.2（無料） |
| CHK | テストの結果の記録 | 記録 | 検証 | Baseline | Baseline | Baseline | Baseline | Baseline | Baseline | 15289 9.2（無料）、15288 6.4.9（無料） |
| DEVR | ドキュメントの評価の報告 | 報告 | 妥当性確認 | なし | なし | Preliminary | Baseline | Updated | Final | 15289 10.17（無料）、15288 6.4.11（無料）、26513（知識） |

Docs だけの 6 行の値は、全て知識で決定した。理由は次のとおりである。

| 記号 | 選択した理由 |
|---|---|
| IMP | 作成するドキュメントと、その管理の方法は、記述を開始する前に決定する。そのため、SDP と同じ値にした |
| STYP | 文の規則は、記述を開始する前に固定する。PDR では、試作のドキュメントの審査で分かった規則を追加した版を Updated にする |
| IMPR | 手順は、計画の後に固定する。そのため、VERP と同じ値にした |
| REVM | 議事録は、各レビューで新しい版を作成する記録である。記録の行の値は、Baseline と「なし」だけで記載する（規則 WD-17） |
| CHK | Docs の検査は、全てのレビューのドキュメントに適用される。そのため、6 回のレビューの全てで新しい版の記録を作成する |
| DEVR | 26513 は、ユーザー向けの情報のレビューと試験を扱う。評価は、USRD の各版に付ける。そのため、USRD と同じ値にした |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
| 2026-11-28 | 和語の言い換えを、「追加する」「適用される」「内容」の分野の標準の用語に修正した。略語の表に STE を追加した。表の値は変えていない |
