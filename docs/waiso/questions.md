# WAISO について、ユーザーに決定してもらう点

このドキュメントは、WAISO の設計のうち、調査で答えが出ず、ユーザーの判断で決定される点を挙げる。問題の形と記号は [generalization.md](generalization.md) による。出典は「調査の名前「節の名前」」の形で示す。調査は [survey/](survey/README.md) にある。略語の元の用語は、generalization.md の「略語」の表にある。generalization.md の表にない略語と記号は、次の表に示す。

| 略語 | 元の用語 |
|---|---|
| EDA | 電子回路の設計の自動化（electronic design automation） |
| KLC | KiCad のライブラリーの規約（KiCad Library Conventions） |
| TLR | トレースリンクの復元（traceability link recovery） |
| SPICE | Simulation Program with Integrated Circuit Emphasis（回路シミュレーター） |
| $\kappa_{\mathrm{C}}$ | Cohen の $\kappa$。偶然の一致を除いた一致の度合いで、1 が完全な一致 |
| qmd | Quarto のマークダウンのファイル |

## 問いと選択肢

| 問い | 選択肢 | 選択肢を支える結果 |
|---|---|---|
| 1. 工程の列 $\Phi$ を、どの区切りにするか | A：15288 の工程 | 15288:2023 は、30 の工程を規定する。15289 は、工程を情報項目に対応付ける。15288 はライフサイクルモデルを規定しない（lifecycle-trace「15288 の工程と 15289 の情報項目」） |
| | B：ECSS のレビューの列 | WASo-organize-harness は、ECSS-E-ST-40C の 6 個のレビューを $\Phi$ にしている。ECSS は出力ごとに、ファイル、DRD、レビューの組を書く（lifecycle-trace「レビューで区切る工程のモデル」） |
| | C：NASA のフェーズと KDP | NASA は、レビューごとに成果物の成熟度を決定する。KDP では、権限者が次のフェーズに進めるかを決定する（同上） |
| | D：B を $\Phi$ にし、C の成熟度を $\mu$ に、A の工程を $\delta$ の属性にする | NASA と ECSS のどちらも、本文に 15288 との対応表を持たない（同上）。D は、generalization.md の仮説である |
| 2. ランドパターンの基準を、どの規格にするか | A：IPC-7351B（2010） | 要件は IPC-7351 を挙げる。KLC の F4.2（1 番ピンの向き）は IPC-7351 を根拠にする（circuit-design「IPC-7351 のランドパターン」） |
| | B：IPC-7352（2023） | 7352 は表面実装と挿入実装の両方を扱う最新のガイドラインである。7352 は、(1) 放熱、(2) 衝撃と振動、(3) リフローのほかのはんだ付けの調整を、ユーザーに委ねる（同上） |
| | C：7352 を基準にし、KLC の値を $\theta_q$ の既定にする | KLC の F5.3 は 7351C を、F6.3 は 7351C と 7352 を挙げる（circuit-design「これから確認する点」） |
| 3. 参照指定に、どの体系を使うか | A：IEC 81346-2 のクラスのコード | 要件は部品の識別に IEC 81346 を挙げる。クラスは定義を読んで選択する。Airbus の事例では、機械学習が候補を示し、人が必ず確認した（circuit-design「参照指定と図記号の扱い」、standards-integration「規格の間の対応」） |
| | B：KiCad の接頭辞 | KLC の S6.1 は接頭辞を 32 個規定する。番号付けと一意性はプログラムで扱える（circuit-design「参照指定と図記号の扱い」） |
| | C：B で設計し、A との対応表を $T$ と $M$ に持つ | 二つの体系を結ぶ対応表は、読んだ範囲になかった（同上） |
| 4. LLM が書く回路図の表現を、どれにするか | A：KiCad の回路図を直接書く | ERC と DRC を、そのまま掛けられる（circuit-design「KiCad の ERC と DRC」） |
| | B：SKiDL の Python から KiCad の回路図とネットリストを作る | PCBSchemaGen は SKiDL の Python で Pass@1 81.3 % を得た。GPT-3.5 に回路を書かせると、Pass@1 の平均は、Python のコードで 21.4 %、SPICE のネットリストで 13.9 % であった（circuit-design「LLM による回路の設計」） |
| | C：ネットリストを書く | HWE-Bench の最良のモデルでは、全体の正しさは 8.15 % であった（同上） |
| 5. ERC と DRC を、強いルールの検査として実行する EDA を、どれにするか | A：KiCad 9 | ERC はピンの型の組合せを、DRC はカスタムの規則（clearance、track_width など）を検査する。KLC の規則のページは 78 個で、36 個に検査のスクリプトがある（circuit-design「規則の検査：プログラムと判断の境目」） |
| | B：ほかの EDA | 調査は KiCad のほかの EDA を読んでいない |
| 6. 要求の取り出しと検査で、適合率と再現率のどちらを優先するか | A：適合率 | 規制のコンプライアンスでは、適合率を再現率より優先する（requirement-extraction「規制の文から要求を取り出す研究」） |
| | B：再現率 | 欠陥の見逃しの損失は大きい。弱い語の LLM の判定は、再現率 0.97 以上、適合率 0.57〜0.68 であった（requirement-extraction「LLM による検査」） |
| 7. 根拠が「知識」の水準の規則に反した成果物を、検閲（送る前にエディターが掛ける検査）で差し戻すか | A：差し戻す | 要求の内容は、本文を買うまで知識の水準にとどまる（requirement-extraction「要件との対応」）。無料で入手した本文の範囲は、1 ページ目だけである。2 ページ目から最後のページまでの要求は、全て知識の水準にある（requirements.md「原文の入手」） |
| | B：注意にとどめる | WASo-JP のレビューは、根拠を引用できた指摘を保持する（[docs/translation/standard/review.md](../translation/standard/review.md)「指摘の書き方」）。知識の水準の規則には、引用できる本文がない |
| | C：水準で分割する（本文と無料の範囲は差し戻し、知識は注意） | 指摘に $(s, c, \ell)$ を付ければ、水準で扱いを分けられる（generalization.md「工程、成果物、トレース」） |
| 8. 本文を買う前に、和訳をどこまで進めるか | A：無料の範囲（目次、まえがき、適用範囲、用語と定義）を今訳す | 定義は要求を含まないので、$T$ は無料の範囲から作れる（requirement-extraction「要件との対応」）。用語集の有無で訳文を比べる試験も、この範囲でできる（translation-terms「これから確認する点」） |
| | B：本文を買ってから訳す | 要件は、和訳を完了した後に規則を統合する順序を決定している（requirements.md「作業の順序」） |
| 9. まえがき（Foreword）を訳すか | A：訳す | 要件は規格の原文を和訳するとし、範囲を限っていない（requirements.md「作業の順序」） |
| | B：訳さない | JIS の原案では、JIS として不要な Foreword は訳さない（translation-terms「規格を訳す単位と一致の規則」） |
| 10. JIS の訳語と IEC の最新版の内容が違うとき、どちらに合わせるか | A：JIS の訳語を使い、違いを注記に書く | 要件は JIS を訳語の根拠に使う（requirements.md「規格」） |
| | B：IEC の最新版に合わせて訳語を作る | JIS C 60050 は MOD の場合があり、IEC の最新版と違う場合がある。要件が基準にする版は、IEC の最新版である（translation-terms「電気技術の用語の日本語の訳語」） |
| 11. 人間が承認する箇所を、どこにするか（複数を選べる） | A：レビューの区切り | NASA の KDP では、権限者が進むか停止するかを決定する（lifecycle-trace「レビューで区切る工程のモデル」） |
| | B：取り消せない操作 | Magentic-UI は、操作の取り消しやすさの 3 値で承認の要否を分割する（lifecycle-trace「人間の承認と来歴の記録」） |
| | C：規則の変更 | Spec Kit では、constitution の変更に保守者のレビューと承認が必要である（standards-integration「仕様駆動の開発のツール」） |
| 12. 管理 GUI で、LLM の判定を人にいつ見せるか | A：人が判断した後 | LLM の判定と説明を見せると、人の判定は LLM に寄った。Stopwatch の事例で、LLM と人の一致の度合い $\kappa_{\mathrm{C}}$ を測定した。人が単独で判定したときは 0.40、LLM の判定を見た後は 0.75 であった（requirement-extraction「LLM による検査」） |
| | B：人が判断する前 | 人が確認する件数には上限 $B_h$ がある（lifecycle-trace「これから確認する点」）。判定を先に見せると、確認する箇所を絞れる |
| 13. qmd を Quarto で描画するか | A：描画する | 要件は、訳文を qmd（Quarto のマークダウン）で書くとする（requirements.md「作業の順序」） |
| | B：描画せず、マークダウンのまま lint とレビューに掛ける | 調査は Quarto の描画を扱っていない。lint とレビューは、今はマークダウンのファイルを読む（[docs/translation/standard/review.md](../translation/standard/review.md)「lint」） |

## 入れなかった問い

調査の「これから確認する点」のうち、次の種類は調査すれば答えが出るので、上の表に入れなかった。

- 規格の本文で決定される問い：IPC-2221C が規定する間隔の値、IPC-2152 のチャートを表す式、JIS Z 8301 の表 3 が規定する形、15289 の対応表が持つ項目の数
- 既存の研究か実験で決定される問い：LLM が電子回路の規格から要求を取り出す精度、日本語の TLR の成績、1 ユニットに指定する用語の項目の数
- 規格どうしの定義を比べて決定される問い：15288 の system element と 81346 の object が同じ概念か
