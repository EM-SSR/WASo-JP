# 規則への適合の自動テスト：先行研究の調査

## 範囲

このトピックは、WAISO-Auth の要件のうち、次の四つの項目に関わる。LLM は大規模言語モデルである。

- 作成するもの：審査を LLM にさせる。
- 一般化：違反の集合 $V(\delta)$ を返す。
- 管理システム：検閲のルールを 4 種類に分け、種類ごとに別の校正者が判定する。
- 規格：規格から規則を作成する。

出典の記録は [compliance-checking-evidence.md](evidence/compliance-checking-evidence.md) にある。重なる WAISO の調査は、[requirement-extraction.md](../../waiso/survey/requirement-extraction.md) と [standards-integration.md](../../waiso/survey/standards-integration.md) である。

結論を先に記載する。建築の規則は、判定に必要なデータの複雑さで 4 クラスに分かれる。ある病院の規制では、要求の 63 % を論理の規則に書き換えられた。LLM が規制の文を形式の規則に訳した F1（適合率と再現率の調和平均）は 0.54〜0.72 である。正解付きの試験で LLM のテストのコードを修正する構成は、判定の一致を 0.47 から 0.85 に上げた。LLM に最終判定をさせた構成は、本物の不具合を見逃した。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [requirements.md](../requirements.md) | WAISO-Auth の要件 |
| [evidence/compliance-checking-evidence.md](evidence/compliance-checking-evidence.md) | この調査の出典の記録 |
| [method.md](method.md) | 先行研究を調査するサブエージェントへの指示 |
| [abbreviations.md](abbreviations.md) | 調査で使用する略語 |

## 一般化した問題

審査を次の問題に一般化する。$q \in Q_d$ は規則、$\delta$ は成果物である。

```math
y_q(\delta) \in L = \{\text{合格},\ \text{違反},\ \text{情報不足},\ \text{人の確認},\ \text{対象外}\}, \qquad
V(\delta) = \{\, q : y_q(\delta) = \text{違反} \,\}, \qquad
Q_d = Q_P \sqcup Q_L \sqcup Q_H
```

$L$ は、ARCHER の判定の値（PASS、FAIL、ALERT、MANUAL_CHECK、NA）をこの順に和訳した。$Q_P$ はプログラム、$Q_L$ は LLM、$Q_H$ は人が判定する規則である。

## 建築の BIM の自動適合テスト

BIM（Building Information Modeling）は、建物の 3D モデルに属性のデータを付与する手法である。

結論は、明示されたデータで決定される規則をプログラムに置く形である。

Eastman ら（2009）は、検査システムの機能を、次の 4 段階にまとめた。

1. 規則の解釈
2. モデルの準備
3. 規則の実行
4. 結果の報告

Solihin・Eastman（2015）は、規則を、判定に必要なデータの複雑さで 4 クラスに分類した。この二つの研究は、二次の資料の要約で参照した。

| クラス | 規則が必要とするもの |
|---|---|
| 1 | 明示されたデータ一つか少数 |
| 2 | 簡単に導く属性の値 |
| 3 | 拡張したデータ構造 |
| 4 | 解の証明（proof of solution） |

Soliman Junior・Formoso は、RDC 50 の 820 の規定から、1,284 の要求を取り出した。RDC 50 は、ブラジルで病院の計画に使用する主な規制である。

| 定性 | 定量 | 定まらない | 論理の規則に書き換えられる | クラス 1、2、3 と 4 |
|---:|---:|---:|---:|---:|
| 56 % | 37 % | 7 % | 63 % | 70 %、28 %、2 % |

Solibri Model Checker での検査は、ツールが決定した情報の構造のため、ほかの要求に広げにくかった。Hjelseth（2016）は、報告には検査しなかった規則も必要であると述べた。Zhang・Ma・Broyd（2022）は、データがない場合の値「unknown」が必要であると述べた。

LLM の前の研究では、意味の自然言語処理と論理の推論で、違反を検出した。IBC（International Building Code）は、米国の建築基準のモデルである。

| 研究 | 対象 | 違反の検出 |
|---|---|---|
| Zhang・El-Gohary 2017 | IBC 2009 の 19 章 | 再現率 98.7 %、適合率 87.6 % |
| Wu ら 2023（I-SNACC） | IBC 2015 の 10 章、実プロジェクト 2 件 | 適合率 95.2 %、再現率 100 % |

まとめると、RDC 50 では、書き換えられる要求の 98 % がクラス 1 と 2 であった。報告には、検査しなかった規則とデータの不足を含める。

- 本文を参照したもの：[Hjelseth 2016](https://www.itcon.org/papers/2016_23.content.07786.pdf)、[Zhang・Ma・Broyd 2022](https://discovery.ucl.ac.uk/10150021/1/2022_EC3_paper%204.26.pdf)
- 本文の一部を参照したもの：[Soliman Junior・Formoso](https://research.hud.ac.uk/media/assets/document/schools/artdesignandarchitecture/research/idl/leanandbimabstracts/7-SolimanJrFormoso.pdf)（拡張要旨）
- 要旨を参照したもの：[Zhang・El-Gohary 2017](https://doi.org/10.1016/j.autcon.2016.08.027)、[Wu ら 2023](https://doi.org/10.36680/j.itcon.2023.001)

## LLM による適合検査と規則の生成

結論は、LLM にテストのコードを記載させ、正解付きの試験で修正する形である。

| 研究 | 設定 | 結果 |
|---|---|---|
| Fuchs ら 2024 | 建築基準を LegalRuleML に訳す。GPT-3.5 の few-shot | F1 は無作為の例で 0.535〜0.606、条項ごとに似た例で 0.703、良い候補 3 本から選択させて 0.720 |
| Hassani ら 2024 | データ処理の契約書を、EU の一般データ保護規則（GDPR）の 46 規則で判定する | GPT-4 の正解率は、文の単位で 41 %、段落の単位で 81 % |
| Iversen・Huang 2025 | 規則の解釈、モデルの準備、実行、報告の段階ごとに評価する | 規則の分類の F1 97 %、実行の正解率 97.7 % |
| Wan ら 2025 | 照明の許容電力。検索拡張生成（RAG）と、検査ツール COMcheck の API（Application Programming Interface）を呼ぶエージェント | RAG はモデルごとに 5,500、7,585、5,400、3,019 W を返した。API は毎回 3,019 W |
| ARCHER（Anand ら 2026） | 実務の規定 10 件から BIM の検査コードを作成する | 判定の一致の平均は、単発の生成で 0.4681、提案の構成で 0.8498 |

ARCHER の一致は、要素ごとの判定で測定する。

```math
A(y, y^{*}) = \frac{|\{\, e \in E_y \cup E_{y^{*}} : y(e) = y^{*}(e) \,\}|}{|E_y \cup E_{y^{*}}|}
```

$y$ は生成したコードの判定、$y^{*}$ は専門家の判定、$E_y$ は判定を付けた要素の集合である。提案の構成は、計画、生成、評価の 3 体を固定のループで回し、学習用の正解と一致するまで最大 30 回修正する。提案の構成の一致は、LLM が呼出しの順を決定する構成の一致より、4 モデルとも 0.008〜0.245 高かった。

まとめると、LLM の直接の判定はモデルごとに揺れた。決定的なエンジンは同じ値を返した。ただし、エンジンが検査できる規則は、エンジンが有する規則に限られた。LLM の検査コードの合格率（24 % と 63.8 %）は [standards-integration.md](../../waiso/survey/standards-integration.md) にある。

- 本文を参照したもの：[Fuchs ら 2024](https://arxiv.org/abs/2407.21060)、[Hassani ら 2024](https://arxiv.org/abs/2404.14356)、[Wan ら 2025](https://arxiv.org/abs/2510.02634)、[ARCHER](https://arxiv.org/abs/2607.25566)
- 要旨を参照したもの：[Iversen・Huang 2025](https://doi.org/10.1016/j.autcon.2025.106707)

## 規則と審査の結果を有する共通のモデル（OSCAL）

OSCAL（Open Security Controls Assessment Language）は、米国国立標準技術研究所（NIST）が規定した言語である。OSCAL では、管理策の定義と評価の結果の両方を、機械が参照できる形式で記載する。結論は、規則を Catalog に、案件での選択を Profile に、判定を Assessment Results に置く形である。OSCAL の層は [standards-integration.md](../../waiso/survey/standards-integration.md) にある。最新版は v1.2.3（2026-08-07 公開、2026-11-23 に確認した）である。

| モデル | 有するもの | WAISO-Auth に当てはめた仮説 |
|---|---|---|
| Catalog | 管理策ごとの要求の文、目標（objective）、評価の方法、パラメーター | 規格ごとの規則 $Q_s$ |
| Profile | 管理策の選択（import）、結合の方法（merge）、調整（modify） | 案件に使用する規則 |
| Assessment Plan | 評価する管理策、対象、道具、タスク | 規則ごとの判定する者 |
| Assessment Results | 観察（observation）、リスク、所見（finding） | $y_q(\delta)$ と根拠 |

所見の状態は satisfied か not-satisfied である。所見の対象は、管理策の文か目標である。観察は、方法（EXAMINE、INTERVIEW、TEST、UNKNOWN）と作成者の型（tool、assessment-platform、party）を有する。

まとめると、OSCAL は規則の定義から判定の結果までを別のモデルで有し、判定ごとに作成者を記録する。OSCAL が決定した状態の値は、情報不足と人の確認を含まない。

- 本文を参照したもの：[Catalog](https://pages.nist.gov/OSCAL/learn/concepts/layer/control/catalog/)、[Profile](https://pages.nist.gov/OSCAL/learn/concepts/layer/control/profile/)、[Assessment Plan](https://pages.nist.gov/OSCAL/learn/concepts/layer/assessment/assessment-plan/)、[Assessment Results](https://pages.nist.gov/OSCAL/learn/concepts/layer/assessment/assessment-results/)、[JSON の参照](https://pages.nist.gov/OSCAL-Reference/models/v1.2.3/assessment-results/json-reference/)、[リリース](https://github.com/usnistgov/OSCAL/releases)

## 判定の分担の方法と、誤った指摘の抑え方

結論は、違反を撤回する判定に証拠を求め、LLM の判定を複数の判定者と反論で絞る形である。

| 研究 | 設定 | 結果 |
|---|---|---|
| EVIDENT（Li ら 2026） | 静的解析の警告 200 件。LLM は解析の範囲を作成する。解析器は、その範囲で誤報を証明する | 誤報（バグでない警告）160 件の 48.8〜63.8 % を除き、確認したバグ 40 件の警告を全て保持した。LLM が最終判定をする構成は、GPT-5.5 でバグの 27.5〜45.0 % を外した |
| Du ら 2026 | 企業の静的解析の警告 433 件 | LLM と静的解析の組合せで、誤報の 94〜98 % を除いた |
| PoLL（Verga ら 2024） | 別の系統の 3 モデルの多数決と GPT-4 単独。人との Cohen の $\kappa$ | 3 データセットで 0.763 対 0.627、0.906 対 0.841、0.867 対 0.830。費用は 7 分の 1 未満 |
| VulTrial（Widyasari ら 2026） | 指摘、反論、要約、判定の 4 体 | 対（ぜい弱なコードとそれを修正したコード）を両方とも正しく判定した数は 81。比較の構成は 40 と 44 |

EVIDENT の著者は、警告の除去には全ての実行の証明が必要であると述べる。要約役を微調整した VulTrial から反論する役を外すと、両方とも正しく判定した対は 96 から 63 に下がった。反論がないと、判定役は指摘をそのまま受け入れた。修正したコードも誤ってぜい弱と判定した対（誤った指摘）は、全 435 対のうち 277 に増えた。議論の回を重ねると、成績は下がった。

先行研究から、次の仮説を立てる。

```math
q \in Q_P \iff q \text{ がクラス 1 か 2 で、判定に必要なデータを } \delta \text{ が有する}, \qquad
y_q(\delta) = \operatorname{maj}_{i=1}^{k} \ell_q^{(i)}(\delta) \quad (q \in Q_L)
```

$Q_P$ のコードは LLM に記載させ、正解付きの試験に通してから使用する。定性の規則は $Q_L$ に、解の証明が必要な規則は $Q_H$ に置く。$\ell_q^{(i)}$ は別の系統の判定者である。違反を撤回するには、プログラムの証拠か人の確認を必要とする。WASo-JP のレビューの反論と判定（[review.md](../../translation/standard/review.md)）は、VulTrial の反論と判定の役に該当する。

まとめると、LLM の最終判定は、誤報と一緒に本物のバグも除いた。証拠を求めた構成は、バグを外さなかった。別の系統の多数決は、人の判定とよく一致した。反論する役は、誤った指摘の受入れを減らした。

- 本文を参照したもの：[PoLL](https://arxiv.org/abs/2404.18796)、[VulTrial](https://arxiv.org/abs/2505.10961)
- 本文の一部を参照したもの：[EVIDENT](https://arxiv.org/abs/2606.15122)（要旨と 1 節）
- 要旨を参照したもの：[Du ら 2026](https://arxiv.org/abs/2601.18844)

## 要件との対応

| 要件の項目 | 一般化した問題 | その問題を扱った研究の結果 |
|---|---|---|
| 作成するもの | 判定 $y_q(\delta)$ を提出の前に出力する | 1 章ずつの試験で再現率 98.7〜100 %。試験で修正する LLM のコードは一致 0.85 |
| 一般化 | $V(\delta)$ を、値 $L$ と分割 $Q_P \sqcup Q_L \sqcup Q_H$ で記載する | ARCHER は 5 値で判定した。OSCAL の所見は 2 値である |
| 管理システム | 判定する者を分け、誤った指摘を減らす | 多数決と反論が効いた。LLM の最終判定は本物のバグを外した |
| 規格 | 規格の文から規則を作成する | LegalRuleML への訳の F1 は 0.54〜0.72。病院の規制では、要求の 63 % を規則にできた |

## これから確認する点

| 確認する点 | 手掛かり | 今分かっている範囲 |
|---|---|---|
| 機械製図と CAE（Computer-Aided Engineering）の規格の要求は、4 クラスにどう分かれるか | RDC 50 の分析の手順 | 割合を測定したのは、病院の規制 1 本である |
| 情報不足と人の確認を、OSCAL の所見でどう記載するか | 所見の reason、観察の独自の型 | 所見の状態の取り得る値は二つである |
| 規格のドキュメントの検査で、多数決と反論はどれほど効くか | PoLL、VulTrial | 測定したのは、質問応答とぜい弱性の検出である |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-30 | 規則 WD-13 が求める範囲、参照するドキュメント、変更の履歴の節を追加した。語彙を分野の標準の用語に修正した |
