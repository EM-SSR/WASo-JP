# Docs、MG、Math の 3 個のプロファイルと管理 GUI を作成する順序の計画（ブートストラップ）

## 範囲

このファイルは、次のものを作成する順序を規定する。

- waiso-for-docs、waiso-for-management、waiso-for-math の 3 個のプロファイル
- 管理システムと管理 GUI の変更（決定 56、61〜63）
- 調査の報告の用語の整理

「フェーズの順序」の図では、矢印が、前のフェーズから後のフェーズに向く。各フェーズの入力は、そのフェーズに矢印を向けたフェーズの成果物である。メインエージェントは、フェーズの合格基準が成り立つことを確認してから、次のフェーズを開始する。形は、[bootstrap.md](bootstrap.md) と同じである。「決定 N」は、[../decisions.md](../decisions.md) の決定の番号である。

この計画は、MG の計画 $\mathcal{P} = (A,\ E_{\mathcal{P}},\ h,\ d,\ \rho,\ b)$ である（[../management/checks.md](../management/checks.md)「計画」）。水準はタスクである。計画は、主題で次の 3 本のファイルに分割する。

| ファイル | 主題 |
|---|---|
| このファイル | フェーズの順序と、フェーズ 0〜2、5〜8 の成果物と合格基準。各フェーズの書き手は、表の「作るもの」の最初の行にある |
| [bootstrap-docs-management-math-code.md](bootstrap-docs-management-math-code.md) | メインエージェントがコードを記載するフェーズ 3、4 の成果物と合格基準 |
| [bootstrap-docs-management-math-schedule.md](bootstrap-docs-management-math-schedule.md) | $\mathcal{P}$ の値。作業の間の辺、所要時間の三点見積り、資源の量、予算、成果物が記載する値（決定 57） |

このファイルで使用する略語は、次のとおりである。ほかの略語は、[generalization-docs-management-math.md](generalization-docs-management-math.md) の略語の表にある。

| 略語 | 元の用語 |
|---|---|
| OBP | ISO の規格の一部を無料で試し読みできる Web サイト（Online Browsing Platform） |
| LH | L（LLM（大規模言語モデル）のエディター）と H（人間）。人間とエディターの両方が評定する規則の、判定者の列の値である（決定 41） |
| CDR | 詳細設計レビュー（Critical Design Review） |

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [bootstrap.md](bootstrap.md) | Design、SW、NW の計画。このファイルと同じ形である |
| [../decisions/docs-management-math.md](../decisions/docs-management-math.md)、[../decisions/gui-usability.md](../decisions/gui-usability.md) | 決定 49〜63 |
| [../decisions/bootstrap-docs-management-math.md](../decisions/bootstrap-docs-management-math.md) | 決定 64〜66。購入した本文のユニットの保存先と和訳、S1000D の版、NID 7120.148 |
| [../documentation/](../documentation/README.md)、[../management/](../management/README.md)、[../math/](../math/README.md) | 各プロファイルの式、検査、規則の候補、工程と成果物の表 |
| [../formalization/tree.md](../formalization/tree.md)、[../formalization/review.md](../formalization/review.md) | 依存の木、型の制約、審査の式 |
| [docs/waiso/translation.md](../../waiso/translation.md)、[docs/translation/standard/review.md](../../translation/standard/review.md) | 規格の和訳の手順と検査、和訳のレビューの手順 |
| [docs/waiso/rules/README.md](../../waiso/rules/README.md) | 規則の表の形 |
| [docs/organize/rules.md](../../organize/rules.md) | D-2 などの、構造の規則 |
| .work/waiso-auth/purchased/README.md | 決定 52 で入手した 10 本の PDF と、text/ のテキスト |

## 部分と書き手

3 個のプロファイルの src($a$) は、次のとおりである（tree.md「依存の木と部分の場所」）。

- src/WAISO-harness/waiso_for_docs
- src/WAISO-harness/waiso_for_management
- src/WAISO-harness/waiso_for_math

src/WAISO-harness、src/WASo-JP-harness、.claude のコードは、メインエージェントが記載する。ライターは、それ以外のファイルを記載する。各フェーズの「作るもの」の最初の行に、書き手を記載する。

購入した ISO の PDF は、.work/waiso-auth/purchased/ の外に複製しない。ISO の PDF の使用許諾は 1 ユーザーである（purchased/README.md）。ライターは、切り分けで purchased/text/ を参照する。購入した本文のユニットは、docs/md-ref/WAISO-JP/ の下の群と規格のディレクトリーに置く（決定 64）。

## フェーズの順序

矢印は、前のフェーズの成果物を後のフェーズが使用することを表す。辺の全体は、schedule.md「作業の間の辺」にある。

```mermaid
flowchart LR
  p0["0 原文の取得"] --> p1["1 切り分けと用語集"]
  p1 --> p2["2 和訳の要否と和訳"]
  p3["3 ハーネスのコード"] --> p1
  p3 --> p2
  p3 --> p4["4 管理システムと管理 GUI"]
  p2 --> p5["5 規則の表の版 1"]
  p3 --> p5
  p4 --> p6["6 スキル"]
  p5 --> p6
  p6 --> p7["7 例"]
  p8["8 用語の整理"]
```

- フェーズ 3 から 1 と 2 への辺は、ログの出力先のパスの変更である。フェーズ 1 のライターは、新しいパスをドキュメントに記載する。フェーズ 2 のライターは、新しいパスにレビューと用語の記録を記載する。
- フェーズ 5 は、次のものを使用する。そのため、フェーズ 5 をフェーズ 2 と 3 の後に置く。
  - 原文のユニットの箇条
  - フェーズ 2 で和訳したユニット
  - 3 個のプロファイルの検査の名前
- フェーズ 8 は、ほかのフェーズの成果物を使用しない。開始から 2 時間の間に置く。この間のサブエージェントの使用量は 13 体以下で、許容値 $R_{\mathrm{agents}} = 20$ 体より 7 体以上少ない（schedule.md「CPM の結果」）。

## リスク

- OBP のページを入手できない規格があるときは、販売ページの概要をユニットにする（translation.md の catalog-abstract）。
- 人間の承認と評定の所要時間は、悲観の値が長い（schedule.md「所要時間の三点見積り」）。JCL を 0.70 以上にするため、計画した終了の時刻 $T^{*}$ を、最頻の値で計算した終了の時刻より後に置く。
- S1000D の取得（作業 t18）は、ユーザーの作業で、クリティカルパスにある。取得の遅延は、そのまま終了の時刻の遅延になる（schedule.md「CPM の結果」）。

## 原文と和訳（フェーズ 0〜2）

原文をユニットにする範囲 $R(s)$ は、決定 48 の訳す範囲と同じで、次の四つである。

- 目次
- 適用範囲
- 用語と定義
- 検査と規則が根拠にする節

和訳は、既定では作成しない（決定 64）。ISO の英語の用語は、基本は英語のまま記載する（決定 60）。

| フェーズ | 作成するもの | 置くディレクトリー | 合格基準 |
|---|---|---|---|
| 0 | 書き手：standards.tsv の行と、data/README.md の group の説明は、メインエージェント。原文の取得は、ライター。S1000D の本文の取得は、ユーザー（作業 t18）。<br>決定 49〜52、66 の規格の集合 $S_{\mathrm{new}} = \mathcal{S}'_{\text{Docs}} \cup \mathcal{S}'_{\text{MG}} \cup \mathcal{S}'_{\text{Math}}$ を、standards.tsv に追加する。決定の表から計数すると、$\lvert\mathcal{S}'_{\text{Docs}}\rvert = 21$、$\lvert\mathcal{S}'_{\text{MG}}\rvert = 29$、$\lvert\mathcal{S}'_{\text{Math}}\rvert = 35$ である。$\mathcal{S}'_{\text{MG}}$ は、決定 66 の NID 7120.148 を含む。3 個の集合は互いに素で、和は 85 本である。MG の 16326 は、既に行がある。そのため、追加する行は 84 個である。24765 は、3 個の集合に入らない共通の規格で、既に行がある。<br>S1000D は、ユーザーが利用条件に同意して最新の Issue を取得し、保存先をメインエージェントに伝える（決定 65）。メインエージェントは、standards.tsv で、S1000D の edition の列に、取得した Issue を記載する。<br>ライターは、次のものを保存する。<br>・本文が無料の 18 件：Docs の 4 件（ISO/IEC 専門業務用指針 第 2 部、DocBook 5.2、DITA 1.3、Diátaxis）、MG の 9 件（ECSS の 4 本、NASA の 3 本、GAO の 2 本）、Math の 5 件（JCGM 100、JCGM 200、MathML 3.0、OpenMath 2.0、DLMF）。NASA の 3 本は、NPR 7120.5F、NPR 7123.1D、NID 7120.148 である<br>・有料の規格の、発行元の試し読みのページ<br>購入した 9 本の規格の本文は、purchased/ に置いたままにする。PDF は 10 本で、13568 は本体と訂正票（Corrigendum）Cor 1 の 2 本である | src/WAISO-harness/data/、docs/sources/standards/ の下の documentation/、management/、math/。S1000D は、ユーザーが伝えた保存先 | 次の五つが全て成り立つ。<br>・$S_{\mathrm{new}} \subseteq \mathrm{ids}(\text{standards.tsv})$ で、id の重複がない。スクリプトで確認する<br>・waiso_standards の結果に、追加した規格が出る<br>・無料の原文と試し読みのページのファイルがある。各ディレクトリーの README.md に、ファイルごとの入手の日付と URL がある<br>・standards.tsv で、S1000D の edition の列が、ユーザーが取得した Issue に一致する<br>・docs/ と src/ の下に、purchased/ の PDF と SHA-256 が同じファイルがない |
| 1 | 書き手：次の 3 体のライター。<br>・切り分けのスクリプトと、根拠の節の一覧<br>・文法の対応表 $V$<br>・語彙の用語集 $T$<br>$T$ と $V$ は、別々のライターが記載する（requirements.md「和訳と執筆の分担」）。<br>1 体目の作業は、次の五つである。<br>・根拠の節の一覧：3 個の分野の次のファイルから、根拠の節を規格ごとに取り出す。<br>　・checks.md<br>　・rule-candidates.md<br>　・rules.md<br>　取り出した節は、translation.md の訳す範囲の表に追加する。この表の節は、ユニットにする範囲である。和訳するかは、フェーズ 2 で決定する（決定 64）<br>・切り分けのスクリプト：原文をユニットとバッチに分割する。購入した本文のユニットは、docs/md-ref/WAISO-JP/{群}/{規格}/ に記載する（決定 64）。{群} は standards.tsv の group の値で、{規格} は規格の ID を英小文字とハイフンにした名前である<br>・md-ref の README：購入した本文のユニットの保存先を、docs/md-ref/WAISO-JP/README.md の「群と規格のディレクトリー」の節に記載する<br>・ログのパス：ログの出力先の新しいパスを、次の 3 本のドキュメントに記載する（code.md「ログの出力先」）。<br>　・docs/waiso/translation.md<br>　・docs/waiso/log/README.md<br>　・docs/waiso-auth/log/reviews/README.md<br>・24765 の用語：24765 の使用する用語の一覧を作成する<br>2 体目は、$V$ に、新しい原文で初めて出る規定の表現の形を追加する。<br>3 体目は、$T$ に、3 個の分野で訳す語を追加する。英語のまま記載する用語の集合 $G$ を選択する列と、用語ごとの承認は作成しない（決定 60）。<br>人間は、$T$ と $V$ の版をまとめて承認する | tools/segment/、docs/waiso/translation.md、docs/md-ref/WAISO-JP/glossary/、docs/md-ref/WAISO-JP/forms.md、docs/md-ref/WAISO-JP/README.md、docs/md-ref/WAISO-JP/{群}/{規格}/、docs/waiso/log/、docs/waiso-auth/log/reviews/ | 次の七つが全て成り立つ。<br>・translation.md「検査」の「原文を全て含む」が、追加した全ての規格で成り立つ<br>・一覧の全ての節が、どれかのユニットに入る<br>・購入した本文の全てのユニットが、docs/md-ref/WAISO-JP/{群}/{規格}/ にある<br>・既にあるユニットとバッチの ID と語数が、切り分けの前と同じである<br>・$T$ の項目の列が、既にある項目の列と同じである<br>・人間が、$T$ と $V$ の新しい版を承認した<br>・3 本のドキュメントのログのパスが、code.md の $\mathrm{path}_{\mathrm{rev}}$ と $\mathrm{path}_{\mathrm{term}}$ に一致する |
| 2 | 書き手：ライター。分野ごとに 1 体。同時に動くライターは 3 体までである。<br>和訳は、既定では作成しない（決定 64）。ライターは、フェーズ 1 の根拠の節の一覧のうち、自分の分野の節ごとに、原文のユニットで規則か検査を記載できるかを判定し、書けないユニットについて理由を記録する。理由を記録したユニットだけを、translation.md「作業の順序」の 5 と 6 で訳す。理由は、規格のディレクトリーの README.md の訳文の一覧に、ユニットごとに記載する。<br>和訳するライターのコンテクストには、ユニットに出る語の項目 $T\vert_u$ と $V$ を追加する。言語の指示は独立した段落にし、英語のまま記載する用語の例文を添える（judgment-docs-management-math.md「英語の用語と Language Confusion」）。<br>同時に動くライターの数 $n_w$ は、次の式で決定する。<br>$4 n_w + n_w + 3 \le R_{\mathrm{agents}} = 20 \iff n_w \le 3$<br>式の 4 は、ライター自身とエディター 3 体の和である。エディターは、検閲の回ごとに起動する。式の 2 項目は、反論のジャッジの数で、ライターごとに同時に 1 体とする。最後の 3 は、メインエージェントのメッセージを検閲するエディターの数である | docs/md-ref/WAISO-JP/{群}/{規格}/。購入した本文の訳文も、同じディレクトリーに置く | 次の四つが全て成り立つ。<br>・追加した全ての規格の全てのユニットに、原文がある<br>・和訳した全てのユニットに、和訳の理由の記録がある<br>・和訳した全てのユニットで、translation.md「検査」の 7 項目が成り立ち、Quarto の描画が通る<br>・全ての時刻 $\tau$ で $u_{\mathrm{agents}}(\tau) \le 20$ である |

## 規則の表の版 1（フェーズ 5）

| フェーズ | 作成するもの | 置くディレクトリー | 合格基準 |
|---|---|---|---|
| 5 | 書き手：ライター。分野ごとに 1 体。<br>3 個の分野の規則の表を追加する。元は、次の行である。<br>・Docs：47 個の候補（WI-1〜WI-47）<br>・MG：41 個の行（WR-1〜WR-41）<br>・Math：28 個の候補（WT-1〜WT-28）<br>ライターは、原文のユニットの箇条を根拠に規則を記載し、次の規則と統合する。<br>・WASo-JP のルール<br>・organize の規則<br>・既にある WAISO の規則<br>列の値は、次のように記載する。<br>・判定者：generalization.md「判定者の分類の方法」の式で決定する。Math の美しさの規則は LH で、理由を記載する（決定 58）<br>・パラメーター：$\Theta^{\varnothing}_d$ の規則は、キー threshold の値を artifact にする（決定 57）<br>・重大と件数：規則ごとに理由と共に記載する（決定 19）<br>・Math：形式の証明がない定理を違反にする規則を置く（決定 59）<br>・MG：NID 7120.148 と NPR 7120.5F が食い違う箇所では、NID 7120.148 の箇条を根拠にする（決定 66）<br>人間は、管理 GUI の「承認リクエスト」で、表のファイルごとの要約を参照し、まとめて承認する | docs/waiso/rules/ | 次の八つが全て成り立つ。<br>・全ての $q$ が $(s, c, \ell, \eta, d)$ を有する<br>・全ての $q$ が、$\mathrm{maj}(q)$ と $n_q$ の理由を有する<br>・全ての行が、tree.md「プロファイルの祖先と型の制約」の三つの式を満たす。スクリプトで確認する<br>・threshold が artifact の規則が、review.md の $Q^{\varnothing}$ の式を満たす<br>・LH の規則が、$r(q) \ne S$ を満たす<br>・Docs の 10 個、MG の 13 個、Math の 8 個の各検査に、規則が 1 件以上ある<br>・水準が本文か無料の規則の箇条について、その箇条を含む原文のユニットがある<br>・3 個の分野の全ての規則で、$\sigma_q$ が承認か廃止である |

## スキルと例（フェーズ 6、7）

| フェーズ | 作成するもの | 置くディレクトリー | 合格基準 |
|---|---|---|---|
| 6 | 書き手：SKILL.md の下書きはライター。.claude/skills とグローバルへの登録は、メインエージェントか人間。<br>waiso-for-docs、waiso-for-management、waiso-for-math の SKILL.md を記載する。次のスキルの説明を更新する。<br>・waiso、waiso-auth：3 個のプロファイルの名前<br>・waso-jp：エージェントの停止、根拠の説明の要求、変更の取消し（ロールバック）、状態の表示のサーバープッシュ | .work/waiso-auth/skills/、各スキルの登録先のディレクトリー | 新しいセッションで、次の四つが全て成り立つ。<br>・3 本のスキルが、D:\work とグローバルの一覧に出る<br>・3 本の SKILL.md が参照できる<br>・waiso と waiso-auth の説明に、3 個のプロファイルの名前がある<br>・waso-jp の説明に、3 個の操作の名前と、サーバープッシュがある |
| 7 | 書き手：ライター。分野ごとに 1 体。<br>3 個の分野の例を 1 個ずつ作成し、工程の表のレビューを CDR まで通す。<br>・Docs：15289 の型を type に有する技術ドキュメント 1 本。成果物の条件 $\mathrm{deliv}(\delta)$ を満たす<br>・MG：SEMP、日程（MSPDI）、タスクの計画 TPL。SEMP は $\lambda = 0$ を記載し、FRR と LRR の列を除外にする（決定 55）<br>・Math：定理を有する qmd 1 本と、各定理の Lean の形式の証明。人間は、管理 GUI で $\mathrm{stmt}^{*}$ を承認する（決定 59） | examples/waiso-auth/ の下の documentation/、management/、math/ | 次の四つが全て成り立つ。<br>・$\mathrm{pass}_{\text{Docs}}(\mathrm{CDR})$、$\mathrm{pass}_{\text{MG}}(\mathrm{CDR})$、$\mathrm{pass}_{\text{Math}}(\mathrm{CDR})$ が真になる。全ての成果物が承認か除外で、$\mathrm{submit}$ が真である<br>・Math の全ての定理 $t$ で $\mathrm{accept}(t)$ が真である（math/formalization.md「定理と形式の証明」）<br>・Math の最終成果物で、LH の全ての規則に人間の評定がある<br>・MG の TPL と SEMP で、$\widehat{\mathrm{JCL}} \ge 0.70$ である |

## 用語の整理（フェーズ 8）

| フェーズ | 作成するもの | 置くディレクトリー | 合格基準 |
|---|---|---|---|
| 8 | 書き手：ライター 1 体。<br>調査の報告で、最後の節の題名を「これから確認する点」に修正する。今の題名は、docs/society/prompts/surveyor.md の 142 行と、docs/waiso-auth/survey/method.md の 75 行が規定する。2026-11-28 に計数すると、今の題名は、log/ の外の 41 本のファイルにある。題名を規定する 2 本も、この 41 本に入る。本文で節を引く文も、同じ題名に修正する。log/ の下の記録は修正しない | docs/society/、docs/translation/survey/、docs/waiso/、docs/waiso-auth/ | 次の二つが全て成り立つ。<br>・log/ の外で、今の題名の文字列の出現が 0 件である<br>・log/ の下の全てのファイルの SHA-256 が、修正の前と同じである |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
| 2026-11-28 | 決定 64〜66 による改訂。次の箇所を修正した。<br>・フェーズ 0：NID 7120.148 を MG の規格に追加し、$\lvert\mathcal{S}'_{\text{MG}}\rvert$ を 29、追加する行を 84 個にした。S1000D は、ユーザーが最新の Issue を取得し、版を取得した Issue にする。合格基準に、S1000D の版の行を追加した<br>・フェーズ 1：購入した本文のユニットの保存先を、docs/md-ref/WAISO-JP/{群}/{規格}/ にした<br>・フェーズ 2：既定では和訳しない形にした。和訳は、理由を記録したユニットに行う。合格基準を、全てのユニットに原文があり、和訳したユニットに理由の記録があることにした<br>・フェーズ 5：規則の根拠を原文のユニットの箇条にした。合格基準の訳文の行を、箇条を含む原文のユニットの行にした。NID 7120.148 を優先する規則の書き方を追加した<br>・フェーズの順序とリスク：フェーズ 2 の名前、フェーズ 8 の区間の使用量、S1000D の取得の作業<br>レビューの指摘に従い、範囲の節の入力の文を 2 文に分割した。フェーズ 1 の 24765 の文に主語を記載した。フェーズ 6 の合格基準、ユニットにする範囲、フェーズ 5 が使用するものを箇条書にした。フェーズ 2 の $n_w$ の式を、式を指す文の直後に移した。フェーズ 1 のライターの作業を、作業ごとの箇条書にした。フェーズ 2 の判定と記録の文を 1 文にした |
