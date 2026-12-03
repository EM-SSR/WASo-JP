# Software のアダプターの仕様：Isabelle

## Scope

このドキュメントは Isabelle のアダプター $A_{\text{Isa}} = (\mathrm{run}_{\text{Isa}},\ \mathrm{conv}_{\text{Isa}},\ \mathrm{map}_{\text{Isa}})$ を規定する。TMB-SDP はツイ数幾何を改訂する開発計画（[sdp.qmd](../../../../common_lang_works/docs/math/process/plans/sdp.qmd)）の識別番号である。このアダプターは TMB-SDP の変更 H2 に該当する。対象は、Archive of Formal Proofs（AFP）の Tarskis_Geometry を使用する Isabelle のブランチである。これは [branches.md](../../../../common_lang_works/docs/math/process/formalization/branches.md) の「Isabelle（AFP Tarskis_Geometry）」の行に該当する。$\mathrm{R}_2$ と N は branches.md の主張の名前である。この 2 個の主張を証明するブランチのうち、Lean を使用しないブランチはこのブランチの 1 本である。

Isabelle2026 は D:/Programs/Isabelle2026 にあり、高階論理（HOL）のセッションのヒープはビルド済みである。

## Notation for description

記号は [languages.md](languages.md) と [languages-lean.md](languages-lean.md) の記号である。「測定」は 2026-12-01 にこのコンピューターで行った測定を指す。「（仮説）」を付けた文はマニュアルと測定のどちらでも確認していない。

## References

| 略称 | ドキュメント | 使用した箇所 |
|---|---|---|
| SYS | [The Isabelle System Manual](https://isabelle.in.tum.de/doc/system.pdf)（2026-10-24 のバージョン。Isabelle2026） | 2.2「System build options」の condition_proofs、2.3「Invoking the build process」、2.4「Print messages from session build database」、2.5 の isabelle export |
| ISAR | [The Isabelle/Isar Reference Manual](https://isabelle.in.tum.de/doc/isar-ref.pdf)（2026-10-24 のバージョン） | 5.15「Oracles」の thm_oracles、6.1.3「Omitting proofs」の oops、6.4.2「Initial and terminal proof steps」の sorry、3.4「Diagnostic commands」の thm_deps |
| AFP-T | [Makarios、Tarski's Geometry Axioms（AFP、2012）](https://www.isa-afp.org/entries/Tarskis_Geometry.html) | ブランチのライブラリー |
| SH | [Hammering Away: A User's Guide to Sledgehammer for Isabelle/HOL](https://isabelle.in.tum.de/doc/sledgehammer.pdf) | 1「Introduction」の証明の再構成 |
| SDP | [sdp.qmd](../../../../common_lang_works/docs/math/process/plans/sdp.qmd) | TMB-SDP の変更 H2 |
| BR | [branches.md](../../../../common_lang_works/docs/math/process/formalization/branches.md) | 対象のブランチ、主張 R₂ と N |
| SyRS | [syrs.qmd](../../../../common_lang_works/docs/math/process/plans/syrs.qmd) | REQ-11 のリークの判定 |
| LG | [languages.md](languages.md) | 記号 |
| LL | [languages-lean.md](languages-lean.md) | 記号 |
| LSMT | [languages-smt.md](languages-smt.md) | SMT のブランチでのソルバーの役割 |
| 15289 | ISO/IEC/IEEE 15289:2019、Content of life-cycle information items (documentation) | 7.2（Description、Generic content）の項目名（scope、notation for description、references、glossary、change history）をこのドキュメントの見出しに使用した。7.2 の本文は WAISO のデータにない（仮説）。JIS X 0171:2020 は 15289 の 2019 年より前の規格を翻訳したものである。そのため、見出しには 15289:2019 の英語の原文を使用した |

## Glossary

| 略語 | 元の用語 |
|---|---|
| AFP | Isabelle の Archive of Formal Proofs |
| HOL | 高階論理（Higher-Order Logic）。Isabelle/HOL は HOL を Isabelle で形式化したものである |
| SARIF | Static Analysis Results Interchange Format。静的解析の結果の形式 |
| SMT | Satisfiability Modulo Theories |

## アダプターが測定する量

拡張子の集合は $\{\texttt{thy}\}$ で、$\mathrm{cap}_{\text{Isa}} = \emptyset$ である。次の 3 個の量は ⊥ である。

- test
- coverage
- complexity

| 量 $\omega$ | Step | run のコマンド | conv |
|---|---|---|---|
| lint | Step(run_build, conv_lint) | `isabelle build -o quick_and_dirty=false -A AFP -d PROJECT SESSION` と `isabelle build_log -v SESSION` | Error と Warning のメッセージと、oops の行 → SARIF |
| type | Step(run_build, conv_type) | lint と同じ | Error のメッセージ → SARIF |
| proof | Step(run_proof, conv_proof) | 節「Isabelle の証明のチェック」の手順 1〜4 | オラクルと公理の集合 → SARIF |

$U_{\text{Isa}}$ は ROOT のファイルが定義するセッションで、$\mathrm{map}_{\text{Isa}}$ はセッションのディレクトリーの下の .thy のファイルを返す。セッションの名前は comparator.json の `session` に記載する。

Windows では、`isabelle` を Isabelle に付属する Cygwin の bash で実行し、パスを /cygdrive/d/… の形にする。

```
D:/Programs/Isabelle2026/contrib/cygwin/bin/bash.exe --login -c "/cygdrive/d/Programs/Isabelle2026/bin/isabelle build …"
```

isabelle build はセッションの依存を考慮してセッションをビルドする。`-d DIR` はセッションのディレクトリーを、`-A ROOT` は AFP のルートを追加する。終了コードは選択したセッションの状態を示す（SYS 2.3）。isabelle build_log はビルドのデータベースから証明系のメッセージを出力し、失敗したビルドのメッセージも出力する。`-v` を付けると情報のメッセージも出力する（SYS 2.4）。測定ではメッセージの見出しは `Error (line 2 of "パス"):` と `Output (line 2 of "パス"):` の形であった。conv_lint は見出しのパスと行を result の file と line にする。lint は .thy のファイルの `oops` の行も result にする。この result の ruleId は oops で、level は warning である。

## Isabelle の証明のチェック

### sorry と oops

sorry を使用できるのは、対話による開発のときか、システムのオプション quick_and_dirty が有効なときである。オラクル（oracle）はカーネルの推論を経ずに定理を作成する Isabelle の機構である。sorry から得た事実の導出はオラクルの呼び出しを含む。この呼び出しは thm_oracles で参照できる（ISAR 6.4.2）。thm_oracles は定理の導出が推移的に使用した全てのオラクルを出力する（ISAR 5.15）。oops は証明の試みを中止し、結果の定理を作成しない（ISAR 6.1.3）。ROOT のオプション condition_proofs は証明のチェックを省く（SYS 2.2）。

測定した結果は次のとおりである。

| 理論の内容 | 結果 |
|---|---|
| quick_and_dirty の既定値 | false（`isabelle options -g quick_and_dirty`） |
| sorry | ビルドのエラー「Cheating requires interactive or quick_and_dirty mode!」 |
| sorry と、ROOT の `options [quick_and_dirty]` | `-o quick_and_dirty=false` を付けても、ビルドは成功した。thm_oracles は `oracles:` と `skip_proof` を出力した |
| `by simp` で証明した定理の thm_oracles | `oracles:` の 1 行 |
| oops で中止した定理の thm_oracles | エラー「Undefined fact」。同じ理論の後のコマンドは実行されなかった |
| 1 個のディレクトリーに 2 個のセッション | エラー「Duplicate use of directory」 |

### オラクルを列挙する手順

1. run_build を実行する。終了コードを $e_{\mathrm{build}}(\delta)$ とする。
2. プロジェクトの ROOT のファイルから、次のオプションを記載した行の集合 $\mathrm{Opt}(\delta)$ を作成する。
   - quick_and_dirty
   - skip_proofs
   - condition_proofs

   .thy のファイルからは `axiomatization` と `oracle` で宣言した名前の集合 $\mathrm{Axz}(\delta)$ を作成する。
3. 出力のディレクトリー OUT に、チェック用のセッション `WAISO_Check = SESSION` を作成する。定理 $t_k \in \mathrm{Thm}(\delta)$ ごとに理論 `Check_k` を 1 個作成する。`Check_k` は SESSION の全ての理論を `"SESSION.理論"` の形で imports に記載し、`thm_oracles t_k` の 1 行を有する。エラーは同じ理論の後のコマンドを停止させるので、理論を定理ごとに分割する。
4. `isabelle build -o quick_and_dirty=false -A AFP -d PROJECT -d OUT WAISO_Check` と `isabelle build_log -v WAISO_Check` を実行する。

`Check_k` は `oracles:` の後にオラクルの名前を出力する。$\mathrm{Orc}(t_k)$ はこれらの名前の集合である。`Check_k` のビルドがエラーになったとき、又は `Check_k` が `oracles:` を出力しないとき、$\mathrm{Orc}(t_k) = \bot$ とする。

```math
\psi_{\text{proof}}^{\text{Isa}}(\delta) = \bigl(\exists t \in \mathrm{Thm}(\delta) :\ \mathrm{Orc}(t) = \bot \ \lor\ \mathrm{Orc}(t) \ne \emptyset\bigr) \ \lor\ \mathrm{Axz}(\delta) \not\subseteq \mathrm{Ax}_{\mathrm{perm}}(\delta) \ \lor\ \mathrm{Opt}(\delta) \ne \emptyset \ \lor\ e_{\mathrm{build}}(\delta) \ne 0
```

$\mathrm{Thm}(\delta)$ と $\mathrm{Ax}_{\mathrm{perm}}(\delta)$ は comparator.json の `theorem_names` と `permitted_axioms` である。定理の名前は「理論の名前.定理の名前」の形で記載する。全ての result の level は error である。ruleId の値はアダプターが出力する文字列で、次の表のとおりである。

| ruleId | 条件 | file |
|---|---|---|
| `sorry` | $\texttt{skip\_proof} \in \mathrm{Orc}(t)$ | 定理の名前 |
| `オラクル` | $\mathrm{Orc}(t) \setminus \{\texttt{skip\_proof}\} \ne \emptyset$ | 定理の名前 |
| `定理がない` | $\mathrm{Orc}(t) = \bot$ | 定理の名前 |
| `許可にない公理` | $a \in \mathrm{Axz}(\delta) \setminus \mathrm{Ax}_{\mathrm{perm}}(\delta)$ | 宣言の .thy のファイルと行 |
| `証明を省く設定` | $\mathrm{Opt}(\delta)$ の行 | ROOT のファイルと行 |
| `カーネルのチェックの失敗` | $e_{\mathrm{build}}(\delta) \ne 0$ | ROOT |

ruleId の `オラクル` はオラクルを指す。

## 証明が使用するソルバー

### $B_i$ に追加するソルバー

Isabelle2026 の contrib には次のソルバーがある。

| ソルバー | バージョン |
|---|---|
| cvc5 | 1.3.4 |
| Z3 | 4.4.0pre-8 |
| veriT | 2026.05 |
| Vampire | 4.8-2 |
| SPASS | 3.8ds-5 |

Sledgehammer は外部のソルバーが発見した証明を、Isabelle で再構成できる証明のテキスト（例えば metis の呼び出し）にして出力する。再構成した証明の推論はカーネルを通る（SH 1）。アダプターはソルバーの集合 $\mathrm{Solv}(\delta)$ と各ソルバーの役割 $\mathrm{role}(s)$ を次の式で決定する。

```math
\mathrm{Solv}(\delta) = \mathrm{Solv}_{\mathrm{call}}(\delta) \cup \mathrm{Solv}_{\mathrm{orc}}(\delta), \qquad
\mathrm{role}(s) = \begin{cases} \text{信頼} & s \in \mathrm{Solv}_{\mathrm{orc}}(\delta) \\ \text{再構成} & \text{それ以外} \end{cases}
```

- .thy のファイルでは証明の方法 `smt` がソルバーを名前で指定する。$\mathrm{Solv}_{\mathrm{call}}(\delta)$ は指定したソルバーの集合である。名前がない `smt` は次の 3 個のソルバーを使用するものとして扱う（仮説）。
  - cvc5
  - veriT
  - Z3
- $\mathrm{Solv}_{\mathrm{orc}}(\delta)$ は $\bigcup_t \mathrm{Orc}(t)$ のいずれかのオラクルの名前が示すソルバーの集合である。

$\mathrm{Solv}(\delta)$ の全てのソルバーはバージョンと役割と一緒に Isabelle のブランチの $B_i$ に入る。smt の再構成も、metis の再構成と同じくカーネルを通ると考える（仮説）。この仮説が成り立てば、カーネルは誤った導出を受理しない。そのため、役割が「再構成」であるソルバーに欠陥があっても、誤った定理は受理されず、証明が失敗する。Sledgehammer の探索で使用しただけで証明のテキストに現れないソルバー（Vampire と SPASS）は $B_i$ に入らない。

### 同じコンポーネントとして扱う条件

コンポーネントの識別子 $\mathrm{id}(s)$ はソルバーのプロジェクトの名前で、バージョンを含まない。したがって、次の 2 組はそれぞれ同じコンポーネントである。

- contrib の cvc5 1.3.4 と、cvc5 のブランチの cvc5 1.4.2
- contrib の Z3 4.4.0pre-8 と、Z3 のブランチの Z3 5.3.3

2 個のバージョンはソースコードを共有し、同じ欠陥を有することがある（仮説）。

共有したコンポーネントは、2 本のブランチの両方で役割が信頼のとき、リークの経路になる。

```math
\mathrm{leak}(s;\ \text{Isa},\ j) \iff \mathrm{id}(s) \in \mathrm{id}(B_{\text{Isa}}) \cap \mathrm{id}(B_j) \ \land\ \mathrm{role}_{\text{Isa}}(s) = \text{信頼} \ \land\ \mathrm{role}_j(s) = \text{信頼}
```

$\mathrm{role}_j(s)$ は SMT のブランチ $j$ でのソルバーの役割である（[languages-smt.md](languages-smt.md)「ブランチの依存の集合」）。Z3 のブランチでは Z3 は常に信頼である。cvc5 のブランチでは Ethos の出力 $c(t)$ が cvc5 の役割を決定する。$c(t) = \texttt{incomplete}$ なら役割は信頼で、$c(t) = \texttt{correct}$ なら役割はチェック済みである。チェック済みは Ethos が証明をチェックしたことを示す。

## ブランチの依存の集合

次の表は Isabelle のブランチの $B_i$ に入るコンポーネントである。REQ-11（[syrs.qmd](../../../../common_lang_works/docs/math/process/plans/syrs.qmd)）のリークの判定はこの表を入力にする。

| コンポーネントの種類 | コンポーネント |
|---|---|
| 翻訳 | $\tau_{\mathrm{Isa}}$：主張を Tarskis_Geometry の言語か HOL の文にする |
| 証明 | プロジェクトの .thy のファイル |
| チェッカー | Isabelle/Pure の推論のカーネル（Isabelle2026。Poly/ML 5.9.2 の上で動作する） |
| 公理 | Isabelle/HOL の公理、$\mathrm{Axz}(\delta) \subseteq \mathrm{Ax}_{\mathrm{perm}}(\delta)$ |
| ライブラリー | Isabelle/HOL、AFP Tarskis_Geometry（Makarios 2012、AFP-T） |
| ソルバー | $\mathrm{Solv}(\delta)$ の各ソルバーと、そのバージョンと役割 |
| ツール | isabelle build と build_log（Isabelle/Scala）、Cygwin |
| アダプター | isabelle.py、ROOT と .thy のファイルの走査、build_log の正規表現 |

## テストの設計

テストのプロジェクトは次の 3 個のファイルから成る。

- ROOT のファイル
- 理論 A.thy
- comparator.json

ROOT は `session W = HOL + theories A` で、comparator.json の `session` は W、`permitted_axioms` は空である。「測定」の列は 2026-12-01 に同じ形の理論で得た結果である。

| 番号 | 種類 | A.thy の証明 | theorem_names | 期待する proof.sarif の result（ruleId、file） | 測定 |
|---|---|---|---|---|---|
| I1 | 合格する証明 | `lemma t: "1 + 1 = (2::nat)" by simp` | A.t | なし | `oracles:` の 1 行 |
| I2 | 失敗する証明 | `lemma t: "1 + 1 = (3::nat)" by simp` | A.t | （`カーネルのチェックの失敗`、ROOT）と（`定理がない`、A.t）の 2 個 | 未測定 |
| I3 | 未完の証明（sorry） | `lemma t: "1 + 1 = (3::nat)" sorry` | A.t | （`カーネルのチェックの失敗`、ROOT）と（`定理がない`、A.t）の 2 個 | Cheating のエラー |
| I4 | ROOT で sorry を許可した証明 | I3 と同じ。ROOT に `options [quick_and_dirty]` を追加する | A.t | （`証明を省く設定`、ROOT の行）と（`sorry`、A.t）の 2 個 | skip_proof |
| I5 | 中止した証明（oops） | `lemma t: "1 + 1 = (2::nat)" oops` | A.t | （`定理がない`、A.t）。lint.sarif に（oops、A.thy の行） | Undefined fact |
| I6 | 許可にない公理 | `axiomatization where ax: "False"` と `lemma t: "1 = (2::nat)" using ax by simp` | A.t | （`許可にない公理`、A.thy の行） | 未測定 |
| I7 | ソルバーを使用する証明 | `lemma t: "(x::nat) + 0 = x" by (smt (cvc5))` | A.t | なし。$B_i$ に（cvc5 1.3.4、再構成） | 証明の方法が失敗した |
| I8 | ツールがない | I1 と同じ。isabelle が roots の下にない | A.t | proof.sarif を作成しない。produce() は lint、type、proof を「ツールがない」と報告する | 未測定 |

## 確認する点

| 確認する点 | 確認の方法 | 現在の状態 |
|---|---|---|
| `smt (cvc5)` と `smt (z3)` が失敗した原因 | I7 の build_log と、contrib のソルバーの設定 | 測定では、2 個とも「Failed to apply initial proof method」になった |
| 名前がない `smt` が使用するソルバー | Isabelle/HOL の smt の設定 | 3 個を使用すると仮定した |
| smt のオラクルの名前と、smt の再構成がカーネルを通るか | `smt_oracle` の設定と、I7 の thm_oracles | Isabelle2026 で `isabelle options` が列挙したシステムオプションに、smt_oracle という名前はなかった |
| 1 個の理論のエラーが同じセッションのほかの理論を停止させるか | 2 個の Check_k の片方をエラーにした測定 | 理論を分割すれば、ほかの理論の thm_oracles は実行される（仮説） |
| 定理が依存する公理を、カーネルの段階で列挙する方法 | ISAR 3.4「Diagnostic commands」の thm_deps と、SYS 2.5 の isabelle export | アダプターが走査するのは、プロジェクトの .thy のファイルの `axiomatization` である |
| AFP Tarskis_Geometry のバージョンと Isabelle2026 との対応 | AFP の公式ページ | 2026-12-01 の時点で、AFP はこのコンピューターにない |
| Isabelle2026 と AFP のライセンス | 各配布物の COPYRIGHT のファイル | 2026-12-01 の時点で確認していない |

## Change history

| バージョン | 日付 | 変更 |
|---|---|---|
| 1 | 2026-12-01 | 最初のバージョン。TMB-SDP の変更 H2 の設計と、Isabelle2026 で測定した結果を記載した |
| 2 | 2026-12-02 | 見出しを ISO/IEC/IEEE 15289:2019 7.2 の項目名にした。証明系の系統はブランチと記載した。構成要素はコンポーネントと記載した。カーネルやチェッカーによる確認はチェックと記載した |
