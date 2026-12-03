---
name: waiso-auth
description: 認証官に出す前の審査を、分野によらない手順で進める。成果物を承認済みの規則で審査し、所見を出すときに使う。所見の分類と扱いを読み、成果物を提出できるかを決定するときにも使う。成果物が工程のレビューを通るかを確認するときにも使用する。工程のレビューは、システム要求レビュー SRR から運用準備レビュー ORR までである。MG では、ミッション定義レビュー MDR からミッション終了レビュー MCR までである。製造のデータの出力のような取り消せない操作の承認を、人間に依頼するときにも使う。規格のデータはスキル waiso に、分野ごとのテストと工程の表はスキル waiso-for-docs、waiso-for-pcb、waiso-for-cad、waiso-for-design、waiso-for-software、waiso-for-neuralware、waiso-for-management、waiso-for-math にある。
---

# WAISO-Auth で成果物を審査する手順

waiso-auth は、分野によらない審査の部分である。waiso-auth は waiso（規格のデータ）を使う。分野のプロファイルは、waiso-auth にテストと工程の表を追加する。waiso-for-docs は、プロファイルの依存の木の根である（決定 53）。waiso-for-management の親は、waiso-for-docs である（決定 53）。waiso-for-math の親は、waiso-for-software である（決定 54）。waiso-for-neuralware は waiso-for-software の上に作成する（決定 38）。

- 規格の一覧、和訳、用語集、規則の表を読む手順は、スキル waiso にある。
- 分野ごとの成果物の作成の手順、テストの名前、工程の表は、次のスキルにある。括弧の中は、分野の名前である。

- waiso-for-docs（Docs）
- waiso-for-pcb（PCB）
- waiso-for-cad（CAD）
- waiso-for-design（Design）
- waiso-for-software（SW）
- waiso-for-neuralware（NW）
- waiso-for-management（MG）
- waiso-for-math（Math）

パスは全て、WASo-JP のリポジトリーのルートからの相対パスである。設計の理由は、次のファイルにある。

- docs/waiso-auth/decisions.md：ユーザーが決定した 32 の内容。「決定 N」はこのファイルの決定である
- docs/waiso-auth/formalization/tree.md：依存の木、成果物の型、当てる規則
- docs/waiso-auth/formalization/review.md：判定の値、所見の分類と扱い、判定者、反論、レビューを通る条件
- docs/waiso-auth/generalization.md：所見の分類と、提出の条件の式

実装は src/WAISO-harness/waiso_auth にある。モジュールの一覧は、src/WAISO-harness/waiso_auth/README.md にある。サブエージェントは、src/WAISO-harness のファイルを変えない。

## 成果物の型と分野から、当てる規則を決定する

管理システムは、成果物のファイル $\delta$ の型 $\mathrm{type}(\delta)$ と分野 $d(\delta)$ を、次の順に決定する（src/WAISO-harness/waiso_auth/artifact.py）。

1. 型を決定する。
   - qmd と md のファイルでは、YAML のヘッダーの type の値を型にする。type には、型を「、」で並べられる（例：部品表、ドキュメント）。
   - ほかのファイルでは、拡張子で型を決定する。拡張子と型の対応は、プロファイルが登録する。STEP のファイルでは、ヘッダーの FILE_SCHEMA と、保存したビューの有無で決定する。
   - 型が決定されないときは、`waiso_check` の target の値を型にする。
2. 分野を決定する。
   - qmd と md のファイルでは、YAML のヘッダーの domain の値を分野にする。
   - domain がないときは、型が属する分野にする。
   - どちらもないときは、分野は 0（全ての分野）である。
3. 当てる規則 $Q(\delta)$ を決定する。$Q(\delta)$ は、次の三つを満たす規則である。
   - 規則の対象 $y(q)$（型の集合。規則の表の「対象」の列に「、」で列挙する）が、成果物の型を一つ以上含む。
   - 規則の分野 $d(q)$ が、0 か成果物の分野である。
   - 規則の状態 $\sigma_q$ が「承認」である。

```math
Q(\delta) = \{\, q : y(q) \cap \mathrm{type}(\delta) \ne \emptyset,\ d(q) \in \{0,\ d(\delta)\},\ \sigma_q = \text{承認} \,\}
```

型「ドキュメント」と「要求仕様」は、全ての分野の型である。分野ごとの型は、スキル waiso-for-docs、waiso-for-pcb、waiso-for-cad、waiso-for-design、waiso-for-software、waiso-for-neuralware、waiso-for-management、waiso-for-math にある。Docs の型（15289 の型）は、ほかの分野の qmd と Markdown の成果物の type にも記載する（決定 53）。

## 規則の状態と判定者

1. `waiso_rules(standard, state)` で、規則の一覧を読む。standard と state は省ける。state には、次の 4 個の状態を指定できる。
   - 提案
   - 承認
   - 要確認
   - 廃止
2. 規則の状態を「承認」にするのは、人間である。人間は、管理 GUI（ブラウザーで開く管理システムの GUI）の「ルール」のビューで承認する。規則の表の行が変わると、状態は「要確認」に戻る。
3. 規則の判定者 $\eta(q)$ を、規則の表の「判定者」の列で確認する。

| 判定者 | 判定するもの | 判定する場所 |
|---|---|---|
| P | プログラムの検査。規則の範囲は S である | `waiso_check` |
| L | エディター 1 体。エディターは、ライターと同じモデルを使い、ライターと別のコンテクストを持つ（決定 12） | `waso_review` の検閲の回 |
| H | 人間 | 管理 GUI の「所見」のビュー |

判定者が L の規則では、判定を 2 段で行う。1 段目で、プログラムが候補を拾う。2 段目で、エディターが候補を判定する。管理システムは、承認した L の規則の文を、エディターのルールに追加する。

## 審査

1. 成果物のファイルを出力し、そのファイルのパスを確認する。パスは、リポジトリーのルートからの相対パスで指定する。
2. `waiso_check(path, target)` を呼ぶ。管理システムは、判定者が P と H の規則で成果物を審査する。
3. 結果を読む。結果の 1 行目は、差戻しと注意の件数と、提出できるかを示す。2 行目から後の各行は、1 件の所見を次の形で示す。

   ```
   - [扱い・分類・判定の値] 規則の ID（規格 箇条、水準） 箇所：指摘の文
   ```

   当てる規則がないとき、結果は「型「…」に当てる、承認した規則はまだない」の 1 行である。所見がないとき、結果は「承認した規則の所見はない。提出できる。」の 1 行である。
4. 判定者が L の規則で審査するときは、成果物のファイルで `waso_review` を受ける。
5. 差戻しの所見を修正し、ファイルを再出力して、手順 2 から繰り返す。

管理システムは、所見を $\Sigma$ の表 waiso_findings に書く。パスと SHA-256 が同じ所見が前の審査で書かれていれば、管理システムはその所見を削除し、新しい所見を書く。所見の証拠は、第三者が判定を繰り返せる値を持つ。

```math
\mathrm{ev}(f) = \bigl(\mathit{path},\ H(\delta),\ \mathit{location},\ \mathit{value},\ \theta_q,\ \mathit{tool},\ \mathit{version}\bigr)
```

$H(\delta)$ はファイルの SHA-256、$\theta_q$ は規則のパラメーターである。

## 判定の値

判定の値は、次の 5 値である（決定 11）。

| 判定の値 | 意味 |
|---|---|
| 合格 | 検査の結果に、規則が受け持つ指摘がない |
| 違反 | 検査の結果に、規則が受け持つ指摘がある |
| 情報不足 | 判定に必要な値が、成果物にない |
| 人の確認 | 判定者が H の規則で、人間がまだ決定していない |
| 対象外 | 規則の対象の型が、成果物の型を一つも含まない |

判定者が P の規則の判定の値は、次の式で決定される。$\mathit{out}_q(\delta)$ は、検査の結果の行のうち、種類（kind）がパラメーターの kinds に入る行である。kinds がない規則では、全ての行である。

```math
z_q(\delta) = \begin{cases}
\text{対象外} & y(q) \notin \mathrm{type}(\delta) \\
\text{情報不足} & \text{判定に必要な値が } \delta \text{ にない} \\
\text{違反} & \mathit{out}_q(\delta) \ne \emptyset \\
\text{合格} & \text{それ以外}
\end{cases}
```

## 所見の分類と扱い

判定の値が合格か対象外の規則からは、所見が出ない。ほかの判定の値の所見は、ISO/IEC 17021-1 の区分で分類する（決定 10）。

```math
\chi(f_q) = \begin{cases}
\text{懸念事項} & \ell(q) = \text{知識} \ \lor\ z_q(\delta) \in \{\text{情報不足},\ \text{人の確認}\} \\
\text{重大な不適合} & \ell(q) \ge \text{無料},\ z_q(\delta) = \text{違反},\ \mathrm{maj}(q) = 1 \\
\text{軽微な不適合} & \ell(q) \ge \text{無料},\ z_q(\delta) = \text{違反},\ \mathrm{maj}(q) = 0
\end{cases}
```

$\ell(q)$ は規則の水準、$\mathrm{maj}(q)$ は規則の表の「重大」の列の値、$n_q$ は「件数」の列の値である。同じ規則の軽微な不適合が $n_q$ 件以上あるときは、それらを全て重大な不適合にする。

分類は、次の扱いになる。

| 分類 | 扱い |
|---|---|
| 重大な不適合 | 差戻し |
| 軽微な不適合 | 差戻し |
| 懸念事項 | 注意 |

17021-1 の 4 番目の区分「改善の機会」は、審査から出ない。注意の所見は、管理 GUI の「所見」のビューに出る。

## 提出の条件

成果物は、差戻しの所見が一つもないときに、提出できる。

```math
\mathrm{submit}(\delta) \iff \{\, f \in \mathcal{F}(\delta) : \mathrm{act}(f) = \text{差戻し} \,\} = \emptyset
```

## 誤った所見を落とす

所見が誤っていると考えるときは、判定者ごとに次の手順をとる（docs/waiso-auth/formalization/review.md の「反論で落とす所見」）。

| 判定者 | 手順 |
|---|---|
| P | 理由を書いた除外を、規則のパラメーターに追加する。人間がパラメーターを承認すると、次の検査から所見が消える |
| L | `waso_rebut` で、ジャッジに 1 回反論する |
| H | 人間が、管理 GUI の「所見」のビューで判定の値を決定する |

## 工程とレビュー

1. `waso_organize_plan(root, model)` で、プロジェクトを工程の表に登録する。model は、プロファイルの工程のモデルの名前である（スキル waiso-for-docs、waiso-for-pcb、waiso-for-cad、waiso-for-design、waiso-for-software、waiso-for-neuralware、waiso-for-management、waiso-for-math）。Docs、MG、Math の model は、順に waiso-docs、waiso-management、waiso-math である。
2. 工程は、欧州宇宙標準化協力機構（ECSS）の次の 6 個のレビューで区切る。MG の工程は、13 個のレビューで区切る。13 個のレビューは、ECSS-M-ST-10C が 4.4.3 で規定する。レビューの表は、スキル waiso-for-management の「工程」にある。

   | 略語 | レビュー |
   |---|---|
   | SRR | システム要求レビュー |
   | PDR | 基本設計レビュー |
   | CDR | 詳細設計レビュー |
   | QR | 適格性確認レビュー |
   | AR | 受入れレビュー |
   | ORR | 運用準備レビュー |

3. 成果物を書いたら、`waso_organize_deliverable(root, code, path=…)` で、成果物の表の記号にパスを付ける。
4. 成果物を `waiso_check` で審査し、提出できる状態にする。
5. 成果物を承認するときは、`waso_organize_deliverable` の maturity に、達した成熟度を指定する。成熟度は、次の 5 段階である。下の段階ほど進んでいる。意味は、分野の工程の表の「成熟度」の節にある。
   - Initial
   - Preliminary
   - Baseline
   - Updated
   - Final
6. `waso_organize_state(root)` で、工程と成果物の状態を読む。承認の後に変わった成果物は、「要更新」になる。

分野 $d$ のレビュー $k$ は、次の条件で通る（docs/waiso-auth/formalization/review.md の「レビューを通る条件」）。

```math
\mathrm{pass}_d(k) \iff \forall \delta \in \Delta_d :\ \mu^{*}(\delta, k) \text{ がある} \Rightarrow
\bigl(\sigma(\delta) = \text{承認} \land \hat\mu(\delta) \ge \mu^{*}(\delta, k) \land \mathrm{submit}(\delta) \land \hat\nu(\delta) \ge \nu(\delta, k)\bigr) \lor \sigma(\delta) = \text{除外}
```

- $\Delta_d$ は、分野 $d$ の成果物の表の行の集合である。
- $\mu^{*}(\delta, k)$ はレビュー $k$ で求める成熟度、$\hat\mu(\delta)$ は承認したときの成熟度である。
- $\mathrm{submit}(\delta)$ は、最新の審査で成果物に出た所見で決定される。
- $\hat\nu(\delta) \ge \nu(\delta, k)$ は、CAD の解析の報告書だけに効く項である。ほかの成果物では、$\nu(\delta, k) = 0$ である。

管理システムの API の /api/waiso-auth/gates?root=（プロジェクトのルート）は、レビューごとに次の値を返す。

- passed：レビューを通るか
- unsubmittable：提出できない成果物の記号
- steps_short：完了した手順の番号が足りない成果物の記号

## 取り消せない操作

1. 取り消せない操作の前に、`waiso_request(kind, target, reason)` で、人間に承認を依頼する。reason には、操作をする理由を書く。理由のない依頼を、管理システムは受け付けない。
2. 人間が、管理 GUI の「承認リクエスト」のビューで、承認か却下を決定する。
3. 承認されるまで、その操作を開始しない。

取り消せない操作には、次のものがある。

- 規則とパラメーターの追加と変更
- 用語集と対応表の版の更新
- 製造のデータの出力。PCB ではガーバーなどの製造のデータ、CAD では製造に出す STEP のデータである。どちらも、成果物の表の記号は FAB である

## 管理 GUI のビュー

waiso-auth は、管理 GUI に次の 6 個のビューを追加する。

| ビュー | 内容 |
|---|---|
| プロファイル | 登録された分野と、その成果物の型 |
| 所見 | 所見の一覧。判定者が H の規則の判定の値を、人間が決定する |
| 評定 | 判定者が LH の規則（美しさ、分かりやすさ、色の調和。決定 41）を、人間が成果物ごとに評定する。途中の成果物では任意で、最終成果物では必要である |
| ルール | 規則の一覧。人間が、規則を承認するか廃止する |
| 承認リクエスト | 取り消せない操作の依頼。人間が、承認か却下を決定する |
| 依存の木 | waiso、waiso-auth、waiso-for-pcb、waiso-for-cad の依存の木 |
