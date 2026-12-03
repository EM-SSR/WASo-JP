# neuralware-judges の規則の表（大規模言語モデルが答えを判定した評価の記録と報告書）

## 範囲

このファイルは、Neuralware の分野で使用する規則の表を有する。規則が確認するものは、大規模言語モデル（LLM）を判定者にした評価の記録と、その評価の報告書である。Neuralware の規則を分割した 4 個のファイルは、[neuralware-artifacts.md](neuralware-artifacts.md) の初めに挙げた。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [README.md](../README.md) | 規則の表の形と、記述の規則 |
| [artifact-checks.md](../../../waiso-auth/neuralware/artifact-checks.md) | テスト nw-judge-swap、nw-judge-reference、nw-judge-consistency の式 |
| [formalization/review.md](../../../waiso-auth/formalization/review.md) | 成果物が記載するしきい値と、判定の値の式 |
| [column-values.md](../column-values.md) | 判定者、分野、重大、件数の決定の方法 |
| [decisions.md](../../../waiso-auth/decisions.md) | WAISO-Auth の決定。決定 42、43 を使用する |
| [neuralware-standards](../../../waiso-auth/survey/neuralware-standards.md) | LLM が判定するときの偏りの調査 |

## このファイルの規則に関わる意図した結果

重大の列は、[column-values.md](../column-values.md) の「決定の方法」で決定する。違反が意図した結果を損なう規則に、1 を付ける。このファイルにある規則では、Neuralware の意図した結果のうち、次の一つで重大を決定した。

- LLM を判定者にした評価で、判定の位置の偏りと誤った合格を抑えてあること

この結果は、[WAISO-Auth の決定](../../../waiso-auth/decisions.md) 43 による。決定 43 は、評価の成果物が、位置を入れ替えた 2 回の判定と、参照の解答を記録することを求める。

## 規格と、規則を立てた範囲

このファイルでは、EU の AI 法（Regulation (EU) 2024/1689）を「AI 法」と記載する。

| 規格 | 版 | 規則を立てた範囲 | 水準 |
|---|---|---|---|
| Regulation (EU) 2024/1689 | 2024-07-12 | 附属書 XI の第 2 節の 1 | 本文 |
| ISO/IEC TR 24027 | 2021（第 1 版） | 6.4.6 | 知識 |
| ISO/IEC TS 4213 | 2022（第 1 版） | 5.3.9 | 知識 |

版は [standards.tsv](../../../../src/WAISO-harness/data/standards.tsv) の版である。

## 根拠にした資料と水準

- AI 法：規則の列には、附属書 XI の第 2 節の項目 1 にある要求の文を、原文のまま写した。この文は、評価の戦略が次の三つを含むことを求める。この文は、規定の表現 shall を含む。水準は本文である。和訳は [annex-xi.qmd](../../../md-ref/WAISO-JP/ai-frameworks/regulation-eu-2024-1689/annex-xi.qmd) にある。
  - 評価の基準
  - メトリクス
  - 評価の制限を特定する方法論
- ISO/IEC TR 24027 と TS 4213：目次で、6.4.6（モデルのバイアス）と 5.3.9（正解のデータ）の見出しを確認した（[docs/sources/standards/neuralware/](../../../sources/standards/neuralware/README.md)）。しかし、位置を入れ替えた判定を記録することと、参照の解答を添えることは、目次の見出しには記載されていない。そこで、WN-17 と WN-18 の要求の内容は、決定 43 と、LLM が判定するときの偏りの調査（[neuralware-standards](../../../waiso-auth/survey/neuralware-standards.md)「LLM で LLM を評価するときの信頼性」）から記載した。規則の列には、目次の見出しを、原文のまま写した。水準は知識である。要求の内容は、節「要求の内容と本文で確認する点」にある。水準が知識の規則の所見は、重大の値によらず、懸念事項になる（[column-values.md](../column-values.md)）。

## 規則の表

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WN-17 | ISO/IEC TR 24027 | 6.4.6 | 知識 | S | 評価の記録 | nw-judge-swap | Model bias | {} | P | NW | 1 | なし |
| WN-18 | ISO/IEC TS 4213 | 5.3.9 | 知識 | S | 評価の記録 | nw-judge-reference | Ground truth | {} | P | NW | 1 | なし |
| WN-19 | Regulation (EU) 2024/1689 | 附属書 XI の第 2 節の 1 | 本文 | S | モデルの評価の報告書 | nw-judge-consistency | Evaluation strategies shall include evaluation criteria, metrics and the methodology on the identification of limitations. | {"threshold": "artifact", "compare": "<=", "tolerance": 0, "metric": "inconsistent"} | P | NW | 1 | なし |
| WN-20 | Regulation (EU) 2024/1689 | 附属書 XI の第 2 節の 1 | 本文 | N | モデルの評価の報告書 | なし | Evaluation strategies shall include evaluation criteria, metrics and the methodology on the identification of limitations. | なし | L | NW | 0 | なし |
| WN-21 | Regulation (EU) 2024/1689 | 附属書 XI の第 2 節の 1 | 本文 | N | モデルの評価の報告書 | なし | Evaluation strategies shall include evaluation criteria, metrics and the methodology on the identification of limitations. | なし | L | NW | 0 | なし |

WN-17 と WN-18 は、評価の記録（JSON）のファイルを審査する。WN-19 は、報告書を審査する。報告書は、評価の記録を、YAML のヘッダーの欄 results.WN-19.records に挙げる。WN-19 の判定は、[formalization/review.md](../../../waiso-auth/formalization/review.md)「しきい値と記録による判定」の式による。この式で、成果物の判定の値が違反になるのは、次の三つのどれかが成り立つときである。

- 成果物が記載した値と、記録から計算した値との差が、tolerance（許容幅）を超える。
- 記録から計算した値が、しきい値を満たさない。
- しきい値を記載した日が、評価を開始した日より後である。評価を開始した日は、記録にある最も早い日付である。

## 規則が判定する項目

WN-19〜WN-21 は、附属書 XI 第 2 節の項目 1 にある同じ要求の文を根拠にする。3 個の規則が判定する内容は、次のとおりである。

- WN-19：メトリクスと評価の基準。位置を入れ替えた 2 回の判定が一致しない組の数は、成果物が評価の前に記載したしきい値以下である。
- WN-20：評価の基準。LLM を判定者にした評価の報告書は、判定するモデルの名前と版と、判定の指示の文を記載する。
- WN-21：評価の制限を特定する方法論。判定するモデルの提供者が評価されるモデルの提供者と同じとき、報告書は、自己の出力を優遇する偏りを評価の制限として記載する。一方のモデルを基に他方を訓練したときも、報告書は同じ制限を記載する。

## 判定者、重大、件数の理由

WN-20 と WN-21 の判定者は L（LLM のエディター）である。この 2 個の規則は、報告書の文字を参照すれば判定できる。そのため、WAISO-Auth の決定 75 に従い、判定者は L である。最終の確認は人間が行える。

| ID | 判定者の理由 | 重大の理由 | 件数の理由 |
|---|---|---|---|
| WN-17 | なし | 入れ替えた判定がないと、判定の位置の偏りを評価の結果から除けない。 | なし |
| WN-18 | なし | 参照の解答がないと、LLM の判定者が誤答を正しいとする誤った合格が増える。 | なし |
| WN-19 | なし | 不一致の組が多いと、評価の結果が、答えの内容によらず位置で決定される。 | なし |
| WN-20 | モデルの名前、版、指示の文は、報告書の文字として参照できる。 | 判定は評価の記録にあるので、名前と指示がなくても、判定の記録は審査できる。 | なし |
| WN-21 | 制限の記述は、報告書の節として参照できる。 | 決定 43 は、判定するモデルの系統を条件にしない。記述がなくても、評価の結果は審査できる。 | なし |

WN-17 と WN-18 は、重大を 1 にした。その理由は、調査（neuralware-standards「LLM で LLM を評価するときの信頼性」）が報告した次の数値である。

- 位置を入れ替えたときの GPT-4 の判定の一貫性は、65.0 % であった。
- 参照の解答を添えると、GPT-4 が誤答を正しいとした回数は、20 回のうち 14 回から 3 回に減った。

## パラメーターの値と根拠

### WN-17 と WN-18 のパラメーター

nw-judge-swap と nw-judge-reference は、パラメーターを使用しない。

### WN-19 のパラメーター

- threshold：artifact。ソースは、不一致の組の数にしきい値を規定していない。そのため、成果物が評価の前に記載する（決定 42）。AI 法の第 9 条第 8 項も、事前に規定したメトリクスとしきい値で試験することを求める。
- compare：<=。不一致の組は、少ないほど良い。
- tolerance：0。不一致の組の数は整数なので、成果物は丸めずに記載できる。
- metric：inconsistent。nw-judge-consistency が返す量の名前である（artifact-checks.md「nw-judge-consistency」）。

## 要求の内容と本文で確認する点

水準が知識の規則の要求の内容と、本文で確認する点は、次のとおりである。

| ID | 要求の内容 | 確認する点 |
|---|---|---|
| WN-17 | 評価の記録にある対比較の判定は、どれも、2 個の答えの位置を入れ替えた判定と組になる。 | ISO/IEC TR 24027 の 6.4.6 が、判定に使用するモデルのバイアスを扱うか |
| WN-18 | 正解のある設問の判定は、参照の解答を有する。 | ISO/IEC TS 4213 の 5.3.9 が、評価で正解のデータを有することを求めるか |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-25 | 最初の版 |
| 2026-11-30 | 規則の列を、根拠の箇条の原文の文（AI 法は附属書 XI 第 2 節の項目 1 にある要求の文、ほかの規格は目次の見出し）にした。WN-20 と WN-21 の判定者を H から L にした（決定 75）。節「要求の内容と本文で確認する点」を表にし、要求の内容の列を追加した。節「規則が判定する項目」を追加した。禁止の語を規定の語にした。 |
