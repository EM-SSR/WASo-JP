# 3 個のプロファイルを作成する順序の計画（ブートストラップ）

## 範囲

このファイルは、次の 3 個のプロファイルを作成する順序を規定する。

- waiso-for-design
- waiso-for-software
- waiso-for-neuralware

各フェーズは、前のフェーズの成果物を入力にする。メインエージェントは、フェーズの合否の条件が成り立つことを確認してから、次のフェーズを開始する。形は、WAISO-Auth（以下 Auth）の計画 [../bootstrap.md](../bootstrap.md) と同じである。

作業の順序は、[../requirements.md](../requirements.md)「作業の順序」による。まず規格を和訳する。その後に、和訳した版を根拠に記載した規則を、既にある規則の表と統合する。「決定 N」は、[../decisions.md](../decisions.md) の決定の番号である。

このファイルで使用する略語は、次のとおりである。ほかの略語は、[generalization.md](generalization.md) の略語の表にある。

- SRR：システム要求レビュー（System Requirements Review）
- PDR：基本設計レビュー（Preliminary Design Review）
- CDR：詳細設計レビュー（Critical Design Review）
- OBP：ISO の規格の一部を無料で試し読みできる Web サイト（Online Browsing Platform）
- LH：判定者を表す値。L は LLM（大規模言語モデル）のエディター、H は人間（Human）である。人間とエディターの両方が評定する規則に、規則の表で付ける（決定 41）

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [../bootstrap.md](../bootstrap.md) | WAISO-Auth を作成する順序の計画。このファイルと同じ形である |
| [../requirements.md](../requirements.md)、[../decisions.md](../decisions.md) | 要件と、ユーザーの決定 |
| [generalization.md](generalization.md) | 3 個のプロファイルの一般化と、記号の表 |
| [../design/](../design/README.md)、[../software/](../software/README.md)、[../neuralware/](../neuralware/README.md) | 各プロファイルの式、検査、工程と成果物の表 |
| [../formalization/tree.md](../formalization/tree.md)、[../formalization/review.md](../formalization/review.md) | 依存の木、型の制約、審査の式 |
| [../formalization/gui.md](../formalization/gui.md) | 管理 GUI の件数の式 |
| [docs/waiso/translation.md](../../waiso/translation.md) | 規格の和訳の手順と検査 |
| [docs/translation/standard/review.md](../../translation/standard/review.md) | 和訳のレビューの手順 |
| [tools/segment/README.md](../../../tools/segment/README.md) | 原文をユニットとバッチに分割するスクリプト |
| [docs/waiso/rules/README.md](../../waiso/rules/README.md) | 規則の表の形 |

## 部分と書き手

部分 $a$ のソースのディレクトリーを src($a$) と記載する。3 個のプロファイルの src($a$) は、次のとおりである（決定 24、tree.md「依存の木と部分の場所」）。

- src/WAISO-harness/waiso_for_design
- src/WAISO-harness/waiso_for_software
- src/WAISO-harness/waiso_for_neuralware

src/WAISO-harness に置くコードは、メインエージェントが記載する（決定 29）。WASo-JP harness のフックが、src/WAISO-harness と .claude へのサブエージェントの書き込みを拒むからである。ライターは、src/WAISO-harness と .claude の外のファイルを記載する。各フェーズの「作るもの」の最初の行に、書き手を記載する。

## フェーズの順序

矢印は、前のフェーズの成果物を後のフェーズが使用することを表す。

```mermaid
flowchart LR
  p0["0 原文と群"] --> p1["1 切り分けと用語集"]
  p1 --> p2["2 和訳"]
  p3["3 Auth、Software、Design のコード（済み）"] --> p4["4 Neuralware のコード"]
  p2 --> p5["5 規則の版 1"]
  p4 --> p5
  p5 -.-> p2
  p3 --> p6["6 管理 GUI"]
  p5 --> p6
  p6 --> p7["7 スキル"]
  p7 --> p8["8 例"]
```

フェーズ 0〜2 の和訳と、フェーズ 3、4 のコードは、並行して進められる。フェーズ 5 の規則は、和訳した版の箇条と、3 個のプロファイルの検査の名前を使用する。そのため、フェーズ 5 をフェーズ 2 と 4 の後に置く。点線は、版 1 の規則が訳していない節を根拠にしたとき、その節をフェーズ 2 で訳すことを表す。

## 日程、資源、責任、リスク

日程：フェーズ 3 は、2026-11-25 に済んだ。ほかのフェーズの日付は未定である。メインエージェントが、フェーズを開始するときに決定する。

資源は、次のとおりである。

- サブエージェント：セッション全体で、同時に動くのは 20 体までである。ライターは、和訳ではバッチごとに、規則と例では分野ごとに 1 体である
- 人間の承認と評定：次の 4 個のフェーズで必要である
  - フェーズ 1：$T$ と $V$ の版
  - フェーズ 5：規則
  - フェーズ 7：スキルの登録
  - フェーズ 8：重要度の分類と、LH の規則の評定
- ツール：フェーズ 3 で追加したツールと、フェーズ 4 で追加する Neuralware のツール

責任：各フェーズの書き手が、そのフェーズの成果物を作成する。メインエージェントが、合否の条件を確認する。

リスクと、そのときの扱いは、次のとおりである。

- OBP のページか無料の原文を入手できない規格があるときは、販売ページの概要を訳す（translation.md「訳文と用語集のディレクトリー構成」の catalog-abstract）。前の和訳では、IEC の 4 本で、配信元のサーバーが 403 を返した
- 3 個の分野の規則で、LLM と人の判定の一致 $a(L, H) \ge a(H, H)$ を測定したものはない（generalization.md「判定者の分類の方法」）。そのため、規則の判定者は P、H、LH のどれかになり、人間の評定の数が増える見込みである（仮説）

## 和訳（フェーズ 0〜2）

訳す範囲 $R(s)$ は、決定 48 による。全文が無料の資料も、有料の ISO の規格と同じく、次の部分を訳す。

- 目次
- 適用範囲
- 用語と定義
- 検査と規則が根拠にする節

ISO/IEC/IEEE 24765 は、使用する用語の項だけを訳す。手順は [docs/waiso/translation.md](../../waiso/translation.md) による。群は、standards.tsv で group の列に記載する値である。

| フェーズ | 作成するもの | 置くディレクトリー | 合否の条件 |
|---|---|---|---|
| 0 | 書き手：原文の取得はライター。standards.tsv の行と、data/README.md の group の説明は、メインエージェント。<br>3 個の分野の規格を standards.tsv に追加する。群は design、software、neuralware である。規格は、次の表にある全ての規格と資料である。<br>・design/formalization.md「規格」の 28 本（決定 33）<br>・software/formalization.md「規格」の表（決定 34）<br>・neuralware/formalization.md「規格」の 2 個の表（決定 35、47）<br>ライターは、無料の原文と、OBP の試し読みのページ（決定 36）を保存する。保存の形は、機械の規格と同じにする（tools/segment/README.md「機械の規格」） | src/WAISO-harness/data/、docs/sources/standards/ の下の design/、software/、neuralware/ | 次の三つが全て成り立つ。<br>・standards.tsv で群を design、software、neuralware とした行が有する規格は、3 個の formalization.md が「規格」の表に挙げる規格と一致する。スクリプトで確認する<br>・waiso_standards の結果に、追加した規格が出る<br>・各規格の原文のファイルがある。群のディレクトリーの README.md に、ファイルごとの入手の日付と URL がある |
| 1 | 書き手：切り分けのスクリプトと、根拠の節の一覧は、ライター。用語集 $T$ と対応表 $V$ は、別々のライターが記載する（requirements.md「和訳と執筆の分担」）。<br>ライターは、検査が根拠にする節を、3 個の分野の checks.md と formalization.md から規格ごとに取り出し、translation.md「機械の規格と 3 分野の規格の訳す範囲」に追加する。24765 の使用する用語の一覧も、同じライターが作成する。切り分けのスクリプトは tools/segment/ に追加し、原文をユニットとバッチに分割する。$T$ には、3 個の分野の表を追加する。$V$ には、新しい原文で初めて出る規定の表現の形を追加する。$T$ と $V$ の版を上げる操作は、人間が承認する（$H_{\mathrm{ap}}$） | tools/segment/、docs/waiso/translation.md、docs/md-ref/WAISO-JP/glossary/、docs/md-ref/WAISO-JP/forms.md | 次の四つが全て成り立つ。<br>・translation.md「検査」の「原文を全て含む」が、追加した全ての規格で成り立つ<br>・一覧に挙げた全ての節が、どれかのユニットに入る<br>・既にあるユニットとバッチの ID と語数が、切り分けの前と同じである<br>・人間が、$T$ と $V$ の新しい版を承認した |
| 2 | 書き手：ライター。バッチごとに 1 体。<br>translation.md「作業の順序」の 5 と 6 で、バッチごとに訳す。ライターのコンテクストには、ユニットに出る語の項目 $T\vert_u$ と $V$ を追加する。レビューは [review.md](../../translation/standard/review.md) の手順による。エディターは、基準からのずれを全て違反として挙げる。2 度目の校正は、1 度目と別のコンテクストのエディターがする | docs/md-ref/WAISO-JP/{群}/{規格}/ | translation.md「検査」の 7 項目が、追加した全てのユニットで成り立つ。Quarto の描画が通る |

## ハーネスのコード（フェーズ 3、4）

| フェーズ | 作成するもの | 置くディレクトリー | 合否の条件 |
|---|---|---|---|
| 3 | 書き手：メインエージェント。2026-11-25 に済んだ。<br>Auth に、次のものを追加した。<br>・依存の木の 3 個のプロファイル（society/plugins.py、waiso_auth の artifact.depends と lineage）<br>・判定者 LH（決定 41）<br>・成果物が記載するしきい値（決定 42、waiso_auth/thresholds.py）<br>・指摘の行の区分 $z$<br>プロファイルのパッケージとして、次のものを記載した。<br>・waiso_for_software：共通の形式の読み取り、重要度の分類の記録、13 個の検査、5 個の言語のアダプター<br>・waiso_for_design：8 個の検査、再実行（決定 39）の API<br>Software の検査のために、次のツールを追加した。<br>・cargo-llvm-cov と llvm-tools-preview<br>・WSL の Kani<br>・hlint と LiquidHaskell<br>・z3（D:\Programs\z3）<br>Design の検査のために、次のツールを追加した。<br>・uv の環境（colour-science、pyebur128、Pillow、Playwright）<br>・axe-core 4.14.1<br>・Chromium<br>試験 test_design.py では、10 件が通った | src(auth)、src(design)、src(software)、src/WAISO-harness/tests | 次の二つが全て成り立つ。<br>・tests/test_review.py、test_software.py、test_design.py が通る<br>・5 個の言語のアダプターが、言語ごとの例のプロジェクトで、共通の形式の出力を返す |
| 4 | 書き手：メインエージェント。<br>メインエージェントは、waiso_for_neuralware を記載する。内容は、neuralware/ の artifact-checks.md と metrics.md が規定する 14 個の検査と、$\Pi_{\text{NW}}$ の登録である。$\Pi_{\text{NW}}$ は、$\Pi_{\text{SW}}$ の上に作成する（決定 38）。検査のツールは、neuralware/checks.md「ツール」の表の版で追加する。各ツールの版を、証拠の tool と version に記載する | src(neuralware)、src/WAISO-harness/tests | 次の六つが全て成り立つ。<br>・検査ごとに、違反を追加した例で $z$ が違反になり、違反のない例で $z$ が合格になる<br>・しきい値を有する 10 個の検査で、$z_q$ が [formalization/review.md](../formalization/review.md)「しきい値と記録による判定」の 4 値を、それぞれの条件の例で返す<br>・分野が NW である Python のソースを審査すると、$d(\delta) = \text{NW}$ になり、$Q(\delta)$ が SW の規則を含む<br>・HARNESSES の列が、tree.md「読み込みの順序」にある 8 個の部分の列に一致する<br>・部分の間で、$\mathrm{TOOLS}$ が互いに素である<br>・フェーズ 3 の試験が、同じ結果を返す |

## 規則の表の版 1（フェーズ 5）

| フェーズ | 作成するもの | 置くディレクトリー | 合否の条件 |
|---|---|---|---|
| 5 | 書き手：ライター。分野ごとに 1 体。<br>3 個の分野の規則の表を追加する。ライターは、和訳した版の箇条を根拠に規則を記載し、次の規則と統合する（requirements.md「作業の順序」の 2）。<br>・WASo-JP のルール<br>・organize の規則（docs/organize/rules.md）<br>・既にある WAISO の規則<br>列の値は、次のように記載する。<br>・判定者：generalization.md「判定者の分類の方法」の式で決定する。$Q_{\mathrm{aes}}$ の規則（generalization.md「判定者の分類の方法」）は LH である（決定 41）。LH の規則には、理由を記載する<br>・パラメーター：$\Theta^{\varnothing}_d$ の規則は、キー threshold の値を artifact にし、compare と tolerance を記載する（決定 42、[formalization/review.md](../formalization/review.md)「規則の表のパラメーターの列」）<br>・重大と件数：規則ごとに理由と共に記載する（決定 19）<br>rules/README.md の一覧と列の説明に、3 個の分野を追加する。人間は、管理 GUI の「承認リクエスト」で、表のファイルごとの要約を参照し、まとめて承認する | docs/waiso/rules/ | 次の八つが全て成り立つ。<br>・全ての $q$ が $(s, c, \ell, \eta, d)$ を有する<br>・全ての $q$ が、$\mathrm{maj}(q)$ の理由と $n_q$ の理由を有する<br>・全ての行が、tree.md「プロファイルの祖先と型の制約」の三つの式を満たす。スクリプトで確認する<br>・threshold が artifact の規則が、formalization/review.md の $Q^{\varnothing}$ の式を満たす<br>・LH の規則が、$r(q) \ne S$ を満たす<br>・Design の 8 個、SW の 13 個、NW の 14 個の各検査に、規則が 1 件以上ある<br>・水準が本文か無料の規則の箇条に、フェーズ 2 の訳文がある<br>・3 個の分野にある全ての規則で、$\sigma_q$ が承認か廃止である |

## 管理 GUI とスキル（フェーズ 6、7）

| フェーズ | 作成するもの | 置くディレクトリー | 合否の条件 |
|---|---|---|---|
| 6 | 書き手：メインエージェント。<br>管理 GUI に、次の 3 個の画面を追加する。<br>・LH の規則の評定：人間が評定 $h$ を追加し、管理システムが $\Sigma$ に記録する（design/formalization.md「判定者」）<br>・Design の再実行：戻る先の活動 $p$ を、人間が選択する。管理 GUI は、フェーズ 3 の API を呼ぶ（決定 39）<br>・依存の木：3 個のプロファイルと、辺 (nw, sw) を描く | src/WAISO-harness/gui/ | 次の五つが全て成り立つ。<br>・LH の規則で、design/formalization.md が $z_q$ の式で区別する 4 個の場合を、画面から入れた評定で再現できる<br>・成果物を変えると、前の評定が $z_q$ に使用されない<br>・$P_{\text{Design}}$ の 5 個の活動の全てで、再実行した後に通ったものとして残るレビューの集合が $\mathit{passed} \setminus \mathrm{redo}(p)$ に一致する<br>・依存の木の辺が $E$ に、ノードの順が HARNESSES の列に一致する<br>・[formalization/gui.md](../formalization/gui.md) の件数の式が、分野 Design、SW、NW と判定者 LH の絞りでも成り立つ |
| 7 | 書き手：SKILL.md の下書きはライター。.claude/skills とグローバルへの登録は、メインエージェントか人間。<br>次の 3 本のスキルの SKILL.md を記載する。<br>・waiso-for-design<br>・waiso-for-software<br>・waiso-for-neuralware<br>スキル waiso と waiso-auth の説明に、3 個のプロファイルを追加する | .work/waiso-auth/skills/、各スキルの登録先のディレクトリー | 新しいセッションで、3 本のスキルが D:\work とグローバルの一覧に出て、SKILL.md が参照できる。waiso と waiso-auth の説明に、3 個のプロファイルの名前がある |

## 例（フェーズ 8）

| フェーズ | 作成するもの | 置くディレクトリー | 合否の条件 |
|---|---|---|---|
| 8 | 書き手：ライター。分野ごとに 1 体。<br>3 個の分野の例を 1 個ずつ作成し、工程の表の SRR、PDR、CDR を通す。<br>・Design：画面 1 個のデザイン。7 形式（決定 44）の成果物を、design/formalization.md「提供の流れ」で作成する<br>・Software：コンポーネントを 2 個持つ Python のパッケージ 1 個。コンポーネントの重要度の分類は、ライターが案を記載し、人間が承認する（決定 45）。例の言語は Python だけである。ほかの 4 個の言語のアダプターは、メインエージェントがフェーズ 3 で測定した<br>・Neuralware：分類のモデル（ONNX）1 個と、モデルを実行する Python のソース。しきい値は、評価の前に成果物に記載する（決定 42） | examples/waiso-auth/ の下の design/、software/、neuralware/ | 次の四つが全て成り立つ。<br>・$\mathrm{pass}_{\text{Design}}(\mathrm{CDR})$、$\mathrm{pass}_{\text{SW}}(\mathrm{CDR})$、$\mathrm{pass}_{\text{NW}}(\mathrm{CDR})$ が真になる。全ての成果物が承認か除外で、$\mathrm{submit}$ が真である<br>・Design の最終成果物では、LH の全ての規則に人間の評定がある<br>・Neuralware の Python のソースに、SW の規則が適用される<br>・threshold が artifact の Neuralware の規則で、全ての成果物が $t_\theta(\delta) \le t_{\mathrm{eval}}(\delta)$ を満たす |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-25 | 最初の版 |
| 2026-11-29 | フェーズ 1 の表で、translation.md の節の名前を、今の見出し「機械の規格と 3 分野の規格の訳す範囲」にした。禁止の語を、「追加する」「内容」「適用される」に置き換えた。作業の順序の文を 2 文に分割した |
