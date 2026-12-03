# 規格の統合：出典の記録

[standards-integration.md](standards-integration.md) に記載した数値と主張の出典である。

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| NIST IR 8477 は、規格の要素を NIST の刊行物の要素に対応させる手順である | [NIST IR 8477](https://doi.org/10.6028/NIST.IR.8477) | 要旨 | 2024 年 2 月、Scarfone、Souppaya、Fagan |
| 対応の元を focal document、相手を reference document と呼ぶ | 同上 | 3 節、6 ページ | 「the NIST publication is called the focal document」 |
| 対応の様式は 4 種類で、向く場面が違う | 同上 | 表 2、9 ページ | concept crosswalk、supportive、set theory、structural |
| supportive の型は 6 個 | 同上 | 4.2 節、11 ページ | supports、is supported by、identical、equivalent、contrary、no relationship |
| supportive の性質は ISO 704 の関係に基づく | 同上 | 4.2 節、12 ページ | example of（5.5.4.2）、integral to（5.5.4.3）、precedes（5.5.5） |
| set theory の根拠は 3 種類 | 同上 | 4.3 節、15〜16 ページ | syntactic、semantic、functional |
| set theory の型は 5 種類 | 同上 | 4.3 節、16 ページ | subset of、intersects with、equal、superset of、no relationship |
| CSF の PR.AC-1 と PF の PR.AC-P1 の例 | 同上 | 4.3 節、16 ページ | 「with a rationale of syntactic, the relationship type would be intersects with」 |
| set theory は、intersects with が少ないときに向く | 同上 | 4.3 節、16 ページ | 「when there are relatively few relationships of type intersects with」 |
| 全ての様式は concept crosswalk に落とせる | 同上 | 4.6 節、19 ページ | 「can be trivially downgraded to concept crosswalks」 |
| intersects with は自動では変換できない | 同上 | 4.6 節、19〜20 ページ、表 7 | 「set theory intersects with relationships cannot be automatically converted」 |
| 81346 の構造化の原則は、工程の進め方によらない | [IEC 81346-1:2022 のプレビュー](https://www.vde-verlag.de/iec-normen/preview-pdf/info_iec81346-1%7Bed2.0%7Db.pdf) | 序文、11 ページ | 「not on how the engineering process itself is carried out」 |
| 15288 の工程は system of interest、system element、system of systems に当てはめる | [ISO/IEC/IEEE 15288:2023](https://standards.ieee.org/ieee/15288/10424/) | 要旨 | 「applied to systems of interest, their system elements, and to system of systems」 |
| RDS の参照モデルを Airbus の DDMS で使用した | [Balslev・Barré 2023](https://www.jmfrri.gr.jp/wp-content/uploads/WG1/2023-04-20_Common-Language-for-Systems-INCOSE_IS2023_65-FINAL.pdf) | 要旨、1 ページ | Digital Design, Manufacturing & Services（DDMS） |
| アスペクトと前置記号 | 同上 | 6 ページ | Function（=）、Product（-）、Location（+）、Type（%）、open to user（#） |
| クラスは ISO 704 と ISO 22274 の原則で定義する | 同上 | 6 ページ | 「defined according to the principles in ISO 704 and ISO 22274」 |
| 関係は part-of、type-of、associative | 同上 | 7 ページ | 「Associative relations are used to relate systems across aspects」 |
| 参照指定は前置記号、英字のコード、番号を、ドットでつなぐ | 同上 | 7 ページ、図 4、図 5 | Dot「.」 Level shift in system breakdown structure |
| 同じ参照指定は同じ system element を指す | 同上 | 6 ページ | 「Same reference designation means same system element」 |
| RDF のグラフで公開した | 同上 | 13〜14 ページ | Resource Description Framework（RDF） |
| 機械学習の候補は、人間が必ず確認する | 同上 | 14 ページ | 「requires a mandatory verification of the suggestion」 |
| OSCAL の層は、下の層の情報を上の層が参照する | [OSCAL の層](https://pages.nist.gov/OSCAL/learn/concepts/layer/) | 冒頭 | 「Each lower layer in the stack provides information structures that are referenced and used by each higher layer.」 |
| 層ごとのモデル | 同上 | Control、Implementation、Assessment の各 Overview | Catalog、Profile、Control Mapping／SSP、Component Definition／Assessment Plan、Assessment Results、POA&M |
| Profile が取り込む管理策は全て Catalog で定義したもの | 同上 | Control Layer Overview | 「Every control imported by a profile must originate within a catalog.」 |
| 評価は特定のシステムの実装の文脈で記載する | 同上 | Assessment Layer Overview | 「assessments are always expressed in the context of a specific system implementation」 |
| 評価から Catalog まで追跡できる | 同上 | Information Traceability and Data Flow | 「native traceability from the assessment layer to the catalog layer」 |
| Control Mapping の関係の型 | 同上 | Control Layer Overview | equivalent-to、subset-of、intersects-with、no-relationship |
| OPA はポリシーとデータを評価して結果を返す | [OPA の Philosophy](https://www.openpolicyagent.org/docs/philosophy) | What is OPA? | 「OPA evaluates policies and data to produce query results」 |
| input と data の区別 | 同上 | The OPA Document Model | 「Base documents pushed synchronously are called "input".」 |
| 決定は構造を有するデータ | 同上 | How Does OPA Work? | booleans、strings、maps など |
| RASE の四つの印 | [Hjelseth・Nisbet 2011](https://cumincades.scix.net/pdfs/w78-2011-Paper-45.pdf) | 2.1 節、3 ページ | requirement、applies、select、exception |
| 一つの検査に一つ以上の requirement | 同上 | 2.1 節、2 ページ | 「It is required that a check contains at least one 'requirement'.」 |
| S と E は除外で働く | 同上 | 2.1 節、3 ページ | 「conversely work by exclusion」 |
| 句の四つ組と、限られた辞書 | 同上 | 2.1 節、3 ページ | topic、property、comparator、target value |
| 適用した対象は 3 種類 | 同上 | 要旨、1 ページ | standard、standards with tables、guidelines |
| 仕様駆動の開発は、仕様を正とし、コードを仕様から作成する | [Spec Kit の spec-driven.md](https://github.com/github/spec-kit/blob/main/spec-driven.md) | Implementation Approaches の節 | 「treating specifications as the source of truth, with code as the generated output」 |
| Spec Kit の constitution は 9 条 | [Spec Kit の spec-driven.md](https://github.com/github/spec-kit/blob/main/spec-driven.md) | The Nine Articles of Development | 「The constitution defines nine articles」 |
| IV〜VI 条はプロジェクトが決定する | 同上 | Articles IV, V & VI | 「intentionally defined by each project's constitution」 |
| specify、plan、tasks の各コマンドと出力 | 同上 | The `/speckit.specify`、`/speckit.plan`、`/speckit.tasks` Command | spec.md、plan.md、tasks.md |
| constitution の変更には、保守者のレビューと承認が必要である | 同上 | Constitutional Evolution | 「Review and approval by project maintainers」 |
| plan のテンプレートは条ごとにゲートを置く | 同上 | Constitutional Enforcement Through Templates | Phase -1: Pre-Implementation Gates |
| Kiro の spec は 3 ファイル | [Kiro の Specs](https://kiro.dev/docs/specs/) | The Three Files | requirements.md、design.md、tasks.md |
| Kiro の工程 | 同上 | Workflow Phases | Requirements、Design、Tasks |
| Kiro の steering の既定のファイル | [Kiro の Steering](https://kiro.dev/docs/steering/) | Default Foundational Steering Files | product.md、tech.md、structure.md |
| steering の読み込みの形 | 同上 | Inclusion Modes | Always、Conditional（fileMatch）、Manual |
| ARCEAK のコンパイルを通る率と論理の合格率 | [ARCEAK](https://arxiv.org/abs/2501.14735) | 要旨 | 63 %（GPT-3.5-Turbo）、24 %（GPT-4-Turbo） |
| 分野の知識を追加した生成のほうが良い | 同上 | 要旨 | 「knowledge-augmented code generation has demonstrated significantly better performance」 |
| Rule2DRC のタスクとレイアウトの数 | [Rule2DRC](https://arxiv.org/abs/2605.15669) | 要旨、1 ページ | 1,000 タスク、13,921 レイアウト |
| API の資料をコンテクストに追加した効果 | 同上 | 5.2 節、7 ページ | 6 万（60K）トークン。pass@1 は 20 ポイント超、pass@20 は 40 ポイント超 |
| SplitTester の成功率（差は 1.1 ポイント） | 同上 | 5.3 節、8 ページ | GPT-OSS-120B、BoN-20 で 62.7 % から 63.8 % |
| OSCAL の各モデルは、使用するモデルを取り込む仕組みを有する | [OSCAL の層](https://pages.nist.gov/OSCAL/learn/concepts/layer/) | Information Traceability and Data Flow | 「Each OSCAL model defined an import mechanism for the OSCAL artifact it uses.」 |
| WASo-organize-harness の $Q$、$\Phi$、$\Delta$ と P-4 | [formalization.md](../../organize/formalization.md) | 「規則の分類の方法」「工程と成果物」 | rules.md、ECSS-E-ST-40C、data/phases.tsv、P-4 |
| 15289 の ISO のページは取得できなかった | https://www.iso.org/standard/74909.html | なし | HTTP 403 |

## 経緯

- 2026-11-21：docs/waiso/requirements.md、docs/organize/formalization.md、docs/society/formalization.md を参照した。
- 論点 1 は、NIST IR 8477 の本文、Balslev・Barré 2023 の本文、IEC 81346-1:2022 のプレビュー、ISO/IEC/IEEE 15288:2023 の要旨で調査した。81346 と 15288 を直接に結ぶ一次資料は、見付からなかった。15289 の ISO のページは HTTP 403 で取得できず、確認する点の表に移した。
- 論点 2 は、OSCAL と OPA の公式ドキュメント、RASE の論文で調査した。Eastman ら 2009 の 4 段階の名前は本文を取得できず、使用しなかった。
- 論点 3 は、Spec Kit と Kiro の公式ドキュメント、Piskala 2026、ARCEAK、Rule2DRC で調査した。Piskala 2026 が引く「誤りの最大 50 % の減少」は二次の引用なので、使用しなかった。RASE を LLM（大規模言語モデル）で付ける Al-Turki ら 2024 は、要旨を取得できず、使用しなかった。
- 初めの稿は 18,584 字で、最大値を超えた。結論の箇条、様式の変換の表、OSCAL のモデルごとの行、ARCEAK の段階の文を削った。
- レビュー 15 の 2 回目の指摘で、Piskala 2026 の段階の表を削り、本文の出典から外した。ARCEAK と Rule2DRC の率は、測定の方法が違うことを本文に記載した。
- レビュー 15 の 4 回目の指摘で、冒頭に結論を置き、用語に説明を添えた。最大値の字数に収めるため、LLM で規格の間の対応を作成する精度の論点を、確認する点の表から外した。精度を測定した一次資料は、参照していない。
