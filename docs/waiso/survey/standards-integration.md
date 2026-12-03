# 規格の統合：先行研究の調査

このトピックは、電子回路を設計するハーネス WAISO の要件のうち、次の五つの項目に関わる。

- **規格**：20 本の規格を、一つのハーネスで使用する。
- **設計書の要素と規格の対応**：設計書の要素ごとに、従う規格を決定する。
- **作業の順序**：和訳した規格の規則を、既存の規則に統合する。
- **管理システムへのつなぎ方**：プラグインとして、WASo-organize-harness と同じ形でつなぐ。
- **一般化**：規格の集合から、規則 $Q$、工程 $\Phi$、成果物 $\Delta$、用語集 $T$ を作成する。

出典の記録は [standards-integration-evidence.md](standards-integration-evidence.md) にある。

五つの項目を、次の問題に一般化する。$\mathcal{S}$ は規格の集合、$M$ は規格どうしで概念を対応させた集合である。

```math
\mathcal{S} = \{ s_1, \dots, s_n \} \ \longmapsto\ (Q,\ \Phi,\ \Delta,\ T,\ M)
```

1. 対応 $M$ は、どの型で記載するか。
2. 規則の定義、実装、評価を、コードの上でどう分離するか。
3. 五つを作成する手順を、人間と大規模言語モデル（LLM）でどう分担するか。

結論を先に記載する。対応は、型と根拠の組で記載する。規則は、定義、実装、評価を別のモデルに分離する。規則の変更は人間が承認する。LLM が規則の文から作成するコードの合格率は、24〜63.8 % にとどまる。

## 規格の間の対応

結論は、概念の組に関係の型と根拠を付けて記載する形である。

### 対応の様式（NIST IR 8477）

米国国立標準技術研究所（NIST）の IR 8477（2024）は、規格や規制の要素を、NIST の刊行物の要素に対応させる手順である。対応の様式は 4 種類ある。

| 様式 | 関係の型 |
|---|---|
| concept crosswalk | 型なし |
| supportive | supports、is supported by、identical、equivalent、contrary、no relationship |
| set theory | subset of、intersects with、equal、superset of、no relationship |
| structural | parent-child（一つの規格の中の階層） |

set theory の様式では、1 件の対応を、概念の組 $(a, b)$、根拠 $\gamma$、型 $\tau$ で記載する。

```math
m = (a,\ b,\ \gamma,\ \tau), \qquad
\gamma \in \{\text{syntactic},\ \text{semantic},\ \text{functional}\}
```

根拠の三つは、次の一致を表す。

- syntactic：語句の一致
- semantic：意味の一致
- functional：実行した結果の一致

型は、根拠と組にして決定する。語が一つ違う二つの文は、syntactic の根拠では intersects with になる。semantic の根拠では、二つの語が同じ意味なら equal になる。

全ての様式は、型と根拠を捨てれば concept crosswalk になる。supportive の性質は、example of（一つの手段）、integral to（欠かせない部分）、precedes（前提）で、ISO 704 の概念の関係に基づく。

### 結果の構造と工程（IEC 81346 と ISO/IEC/IEEE 15288）

IEC 81346-1:2022 の序文によると、構造化の原則は、工程で順に定まった設計の結果に基づく。そのため、この原則は工程の進め方によらない。ISO/IEC/IEEE 15288:2023 は、ライフサイクルの工程を記述する枠組みである。その工程を当てはめる対象は、次の三つである。

- system of interest
- その system element
- system of systems

Balslev・Barré（2023）は、Airbus の事例で、分野によらない参照モデルを作成した。モデルは、IEC 81346 の参照指定システム（RDS）に従う。

| 仕組み | 内容 |
|---|---|
| アスペクト | 機能（=）、製品（-）、場所（+）、型（%）、ユーザーが決定する（#） |
| 関係 | part-of で分解する。type-of でクラスのライブラリーを作成する。associative でアスペクトの間を結ぶ |
| クラス | ISO 704 と ISO 22274 の原則で定義し、英字のコードで表す |

```math
\mathrm{RD} = p\ \alpha_1 n_1 \,.\, \alpha_2 n_2 \,.\, \cdots \,.\, \alpha_k n_k, \qquad p \in \{=,\ -,\ +,\ \%,\ \#\}
```

$\alpha_i$ はクラスのコード、$n_i$ は番号である。同じ参照指定は、表し方と呼び名が違っても、同じ system element を指す。クラスを付ける作業では、機械学習が候補を示し、人間が必ず確認する。

まとめると、規格の間の対応は、概念の組に関係の型と根拠を付けて記載する。IEC 81346 は結果の構造を、ISO/IEC/IEEE 15288 は工程を受け持つ。二つを直接に結ぶ対応は、参照した範囲になかった。NIST の supportive の性質と RDS のクラスは、どちらも ISO 704 に基づく。

- 本文を参照したもの：[NIST IR 8477](https://doi.org/10.6028/NIST.IR.8477)、[Balslev・Barré 2023](https://www.jmfrri.gr.jp/wp-content/uploads/WG1/2023-04-20_Common-Language-for-Systems-INCOSE_IS2023_65-FINAL.pdf)
- 本文の一部を参照したもの：[IEC 81346-1:2022 のプレビュー](https://www.vde-verlag.de/iec-normen/preview-pdf/info_iec81346-1%7Bed2.0%7Db.pdf)（序文、適用範囲）
- 要旨を参照したもの：[ISO/IEC/IEEE 15288:2023](https://standards.ieee.org/ieee/15288/10424/)

## 規則のコード：定義、選択、実装、評価の分離

結論は、規則の定義、選択、実装、評価を別のモデルに分離する形である。

### OSCAL の層

NIST の Open Security Controls Assessment Language（OSCAL）は、セキュリティーの管理策（control）と評価を、機械が参照できる形で記載する言語である。モデルを三つの層に積み、下の層の情報を上の層が参照する。

| 層 | モデル | 記載するもの |
|---|---|---|
| 管理策 | Catalog、Profile、Control Mapping | 管理策の定義、ベースラインへの選択と変更、規格の間の対応 |
| 実装 | System Security Plan（SSP）、Component Definition | ベースラインの下でのシステムの実装、部品ごとの設定 |
| 評価 | Assessment Plan、Assessment Results、Plan of Action and Milestones（POA&M） | 評価の計画、結果、対処 |

Profile が取り込む管理策は、全て Catalog で定義したものである。評価は、システムごとの実装を対象に記載する。こうして、評価から Catalog の定義まで追跡できる。

### 決定と強制の分離（Open Policy Agent）

Open Policy Agent（OPA）は、汎用のポリシーエンジンである。サービスは、ポリシーの決定をクエリーで OPA に任せる。

```math
d = \mathrm{eval}(\pi,\ D,\ x)
```

$\pi$ は宣言型の言語 Rego で記載したポリシー、$D$ はデータ、$x$ はクエリーの input である。$d$ は構造を有するデータで、サービスはこれを使用して動く。

### 規範の文の印付け（RASE）

Hjelseth・Nisbet（2011）の RASE は、規範の文に四つの印を付けて、検査できる規則にする方法である。

| 印 | 付ける句 |
|---|---|
| Requirement | 「shall」「must」の句。一つの検査に一つ以上 |
| Applies | 範囲を狭める句 |
| Select | 範囲を広げる句 |
| Exception | 「unless」の句 |

印を付けた句は、全て次の四つ組で記載する。

```math
\text{句} = (\text{topic},\ \text{property},\ \text{comparator},\ \text{target value})
```

topic と property は、規範の中で定義した語と慣行の語から成る、限られた辞書から選択する。適用した対象は、建築の分野の規格とガイドラインである。

まとめると、規則のコードは、定義、選択、実装、評価を分離する。OSCAL は、それぞれを Catalog、Profile、SSP、Assessment に置く。OPA は、決定をエンジンに、強制をサービスに置く。RASE は、文を四つの印と四つ組の句に分割する。句の topic と property は、規範で定義した語と慣行の語の辞書から選択する。

- 本文を参照したもの：[OSCAL の層](https://pages.nist.gov/OSCAL/learn/concepts/layer/)、[OPA の Philosophy](https://www.openpolicyagent.org/docs/philosophy)
- 本文の一部を参照したもの：[Hjelseth・Nisbet 2011](https://cumincades.scix.net/pdfs/w78-2011-Paper-45.pdf)（1〜3 ページ）

## 規格から規則、工程、成果物を作成する手順

結論は、規則、工程、成果物をファイルで分け、規則の変更を人間が承認する形である。LLM が規則の文から作成するコードの合格率は、まだ低い。

### 仕様駆動の開発のツール

仕様駆動の開発（spec-driven development）は、仕様を正とし、コードを仕様から作成する開発である。

次の表で、四つの仕組みを比べる。

| 仕組み | 規則 $Q$ | 工程 $\Phi$ | 成果物 $\Delta$ | $T$ |
|---|---|---|---|---|
| GitHub Spec Kit | constitution.md の 9 条。IV〜VI 条はプロジェクトが決定する | specify、plan、tasks、実装 | spec.md、plan.md、tasks.md | なし |
| Kiro | steering の product.md、tech.md、structure.md | 要求、設計、タスク | requirements.md、design.md、tasks.md | なし |
| OSCAL | Catalog、Profile | 評価の計画と結果 | SSP、Component Definition | なし |
| WASo-organize-harness | rules.md（範囲 S、W'、N、F） | ECSS-E-ST-40C のレビューの列 | phases.tsv の表と状態機械 | なし |

Spec Kit では、plan を作成するテンプレートが、constitution の条ごとにゲート（Phase -1 Gates）を置く。constitution を変えるには、プロジェクトの保守者のレビューと承認が必要である。

表の中で、成果物ごとの承認の状態を有するのは、WASo-organize-harness だけである。

### LLM で規則の文からテストのコードを作成する

| 研究 | 設定 | 結果 |
|---|---|---|
| ARCEAK（2025） | 建築の規則の文から情報を抽出し、検証のコードを作成する | コンパイルを通る率 63 %（GPT-3.5-Turbo）、論理の合格率 24 %（GPT-4-Turbo） |
| Rule2DRC（2026） | チップのレイアウトの規則から、設計規則の検査（DRC）のスクリプトを作成する。1,000 タスク、評価用レイアウト 13,921 個 | GPT-OSS-120B が 20 本を作成し、テストで 1 本を選択すると、成功率は 63.8 % であった |

Rule2DRC は、KLayout が公開する API の資料（6 万トークン）を、プロンプトに追加した場合と追加しない場合で比べた。資料を追加すると、1 本で正しい率（pass@1）は 20 ポイント超、20 本のうち 1 本でも正しい率（pass@20）は 40 ポイント超上がった。ARCEAK でも、分野の知識を追加した生成は、追加しない生成より良い結果を示した。

まとめると、Spec Kit と Kiro は、規則、工程、成果物を別のファイルに分割する。Spec Kit の規則の変更は、人間が承認する。四つの仕組みは、どれも用語集を有しない。LLM が作成したコードの合格率は、ARCEAK で 24 %、Rule2DRC で 63.8 % であった。二つは、課題と測定の方法が違う。

- 本文の一部を参照したもの：[Spec Kit の spec-driven.md](https://github.com/github/spec-kit/blob/main/spec-driven.md)、[Kiro の Specs](https://kiro.dev/docs/specs/)、[Kiro の Steering](https://kiro.dev/docs/steering/)、[ARCEAK](https://arxiv.org/abs/2501.14735)、[Rule2DRC](https://arxiv.org/abs/2605.15669)

## 要件との対応

| 要件の項目 | 一般化した問題 | その問題を扱った研究の結果 |
|---|---|---|
| 規格 | 規格どうしの対応 $M$ を記載する型 | NIST の 4 様式は、全て型のない対応表に落とせる。set theory の様式は、根拠と型の組で記載する |
| 設計書の要素と規格の対応 | 結果の構造と工程の対応 | IEC 81346 は結果を構造にし、15288 は工程を system element に適用する |
| 作業の順序 | 規範の文を、検査できる規則に変える | RASE は、四つの印と四つ組の句で文を規則にする |
| 管理システムへのつなぎ方 | 規則の検査と成果物の状態を、プラグインとして共通の管理システムにつなぐ形 | OSCAL は評価から定義まで追跡できる。OPA は決定と強制を分離する |
| 一般化 | 規格の集合から五つを作成する手順 | Spec Kit と Kiro は規則、工程、成果物をファイルで分割する。LLM のコードの合格率は 24 % と 63.8 % である |

## これから確認する点

| 確認する点 | 手掛かり | 今分かっている範囲 |
|---|---|---|
| 15288 の system element と、81346 の object は同じ概念か | 両規格の用語の定義 | 15288 は要旨だけを参照した |
| ISO/IEC/IEEE 15289 は、15288 の工程をどの情報項目に対応させるか | 15289 の本文 | ISO のページは取得できなかった（HTTP 403） |
| 20 本の規格の間で、intersects with はどれほど多いか | NIST IR 8477 の 4.3 節 | 20 本の間の対応は、まだない |
| IPC の規則の文を、RASE の印で記載できるか | RASE を適用した対象は、建築の分野の規格とガイドラインである | 電子回路の規格に適用した研究は、見付からなかった |
| 用語集 $T$ を規格の用語の定義から作成する手順はあるか | ISO 704、IEC 60050、RASE の辞書 | 手順を比べた研究は、見付からなかった |
| 規格の版が上がったとき、$Q$ をどう追従させるか | OSCAL の Profile、WASo-organize-harness の P-4（承認後の変化を「要更新」にする規則） | 扱った研究は、見付からなかった |
