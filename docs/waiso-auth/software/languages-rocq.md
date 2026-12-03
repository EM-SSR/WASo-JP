# Software のアダプターの仕様：Rocq

## Scope

このドキュメントは Rocq のアダプター $A_{\text{Rocq}} = (\mathrm{run}_{\text{Rocq}},\ \mathrm{conv}_{\text{Rocq}},\ \mathrm{map}_{\text{Rocq}})$ を規定する。TMB-SDP はツイ数幾何を改訂する開発計画（[sdp.qmd](../../../../common_lang_works/docs/math/process/plans/sdp.qmd)）の識別番号である。このアダプターは TMB-SDP の変更 H1 に該当する。対象は [branches.md](../../../../common_lang_works/docs/math/process/formalization/branches.md) の次の 2 本のブランチである。

- GeoCoq
- Rocq で形式化した量化子消去（Cohen・Mahboubi 2012。節「References」の CM）

アダプターが使用するコンポーネントのバージョンとインストール先は次の表のとおりである。

| コンポーネント | バージョン | インストール先 |
|---|---|---|
| Rocq（Rocq Platform 2026.07.0） | 9.1.0（OCaml 4.14.2 でコンパイル） | D:/Programs/Rocq-Platform-2026.07.0/bin の rocq.exe、rocqchk.exe |
| mathcomp-real-closed | Rocq Platform に含まれるバージョン | lib/coq/user-contrib/mathcomp/real_closed（qe_rcf.vo） |
| GeoCoq | 2.5.0。Coinc、Axioms、Main の 183 個の .v をコンパイル済み | D:/Programs/GeoCoq-2.5.0-src/theories |

GeoCoq の Algebraic は mathcomp 2.0 未満を要求するので、コンパイルしていない。Rocq Platform の bin には make がない。そのため run_build は rocq dep と rocq compile を直接実行する。

## Notation for description

記号は [languages.md](languages.md) と [languages-lean.md](languages-lean.md) の記号である。「測定」は 2026-12-01 にこのコンピューターで行った測定を指す。「（仮説）」を付けた文はドキュメントと測定のどちらでも確認していない。

## References

| 略称 | ドキュメント | 使用した箇所 |
|---|---|---|
| RM-C | [Rocq 9.1.0 Reference Manual, The Rocq Prover commands](https://rocq-prover.org/doc/V9.1.0/refman/practical-tools/coq-commands.html) | 節「Batch compilation (rocq compile)」、節「Compiled libraries checker (rocqchk)」 |
| RM-V | [Rocq 9.1.0 Reference Manual, Commands](https://rocq-prover.org/doc/V9.1.0/refman/proof-engine/vernacular-commands.html) | 節「Requests to the environment」の Print Assumptions、節「Quitting and debugging」の Redirect |
| RM-P | [Rocq 9.1.0 Reference Manual, Proof mode](https://rocq-prover.org/doc/V9.1.0/refman/proofs/writing-proofs/proof-mode.html) | 節「Entering and exiting proof mode」の Qed と Admitted |
| RM-U | [Rocq 9.1.0 Reference Manual, Utilities](https://rocq-prover.org/doc/V9.1.0/refman/practical-tools/utilities.html) | _CoqProject の `-Q` と `-R` |
| CM | Cohen・Mahboubi、Formal proofs in real algebraic geometry: from ordered fields to quantifier elimination（Logical Methods in Computer Science 8 巻 1 号、2012） | 量化子消去の形式化 |
| RC | [math-comp/real-closed の README](https://github.com/math-comp/real-closed) | 論理パス mathcomp.real_closed、qe_rcf.v の rcf_satP |
| SDP | [sdp.qmd](../../../../common_lang_works/docs/math/process/plans/sdp.qmd) | TMB-SDP の変更 H1 |
| BR | [branches.md](../../../../common_lang_works/docs/math/process/formalization/branches.md) | 対象の 2 本のブランチ |
| SyRS | [syrs.qmd](../../../../common_lang_works/docs/math/process/plans/syrs.qmd) | REQ-11 のリークの判定 |
| LG | [languages.md](languages.md) | 記号、ツールがないときの判定の値 |
| LL | [languages-lean.md](languages-lean.md) | 記号 |
| 15289 | ISO/IEC/IEEE 15289:2019、Content of life-cycle information items (documentation) | 7.2（Description、Generic content）の項目名（scope、notation for description、references、glossary、change history）をこのドキュメントの見出しに使用した。7.2 の本文は WAISO のデータにない（仮説）。JIS X 0171:2020 は 15289 の 2019 年より前の規格を翻訳したものである。そのため、見出しには 15289:2019 の英語の原文を使用した |

## Glossary

| 略語 | 元の用語 |
|---|---|
| SARIF | Static Analysis Results Interchange Format。静的解析の結果の形式 |

## アダプターが測定する量

拡張子の集合は $\{\texttt{v}\}$ で、$\mathrm{cap}_{\text{Rocq}} = \emptyset$ である。次の 3 個の量は ⊥ である。

- test
- coverage
- complexity

| 量 $\omega$ | Step | run のコマンド | conv |
|---|---|---|---|
| lint | Step(run_build, conv_lint) | `rocq dep -f _CoqProject -sort` と、出力の順の `rocq compile ARGS FILE` | 診断 → SARIF |
| type | Step(run_build, conv_type) | lint と同じ | level が error の診断 → SARIF |
| proof | Step(run_proof, conv_proof) | 節「Rocq の証明のチェック」の手順 1〜4 | 公理の集合 → SARIF |

$U_{\text{Rocq}}$ は _CoqProject を有するディレクトリーで、$\mathrm{map}_{\text{Rocq}}$ は _CoqProject が列挙する .v のファイルを返す。_CoqProject の `-Q` と `-R` の行は物理的なディレクトリーを論理パスに対応させる（RM-U）。ARGS はこの 2 種類の行の引数である。ハーネスは tools.json に記載した roots の下で Rocq Platform と GeoCoq のディレクトリーを探す。GeoCoq は Rocq Platform の user-contrib にないので、アダプターは GeoCoq のディレクトリーを ARGS に追加する。このコンピューターで追加する引数は `-Q D:/Programs/GeoCoq-2.5.0-src/theories GeoCoq` である。

run_build は `rocq dep -sort` が出力した順に、全ての .v のファイルをコンパイルする。$e_{\mathrm{build}}(\delta)$ は、全てのコンパイルの終了コードが 0 のとき 0、それ以外のとき 1 である。測定では `rocq dep -f _CoqProject -sort` はファイルの名前を依存の順に 1 行で出力した。

診断は、測定では次の形であった。

```
File ".\B.v", line 1, characters 31-42:
Error: Unable to unify "3" with "1 + 1".
```

警告の本文は複数の行にわたる。最後の行は `[default-output-directory,filesystem,default]` のような名前の列である。

conv_lint は `File` の行とその次の `Error:` か `Warning:` の行の組を 1 個の result にする。result の欄は次のとおりである。

- ruleId：rocq
- file：`File` の行のパス
- line：`line` の後の番号
- level：Error のとき error、Warning のとき warning

## Rocq の証明のチェック

### 定理の集合と許可した公理

comparator.json はプロジェクトのルートにある。$\mathrm{Thm}(\delta)$ と $\mathrm{Ax}_{\mathrm{perm}}(\delta)$ は Lean と同じく comparator.json の `theorem_names` と `permitted_axioms` である。定理の名前は論理パスを含む完全な名前（例えば `W.A.t`）で記載する。comparator.json がないと、アダプターは $\mathrm{Thm}(\delta)$ を読み込めない。このとき判定の値は情報不足になる（languages.md「ツールがないときの判定の値」）。

Rocq のカーネルは公理を有しない。そこで、Rocq で標準とする公理の集合を $\mathrm{Ax}_0^{\text{Rocq}} = \emptyset$ にする。ライブラリーが宣言する公理（例えば Stdlib の排中律）のうち、許可するのは `permitted_axioms` が列挙する公理である。

### 公理を列挙する手順

1. run_build を実行し、$e_{\mathrm{build}}(\delta)$ を決定する。
2. $\mathrm{Thm}(\delta)$ の $k$ 番目の定理 $t_k$ ごとに、出力のディレクトリーに `WaisoAx_k.v` を作成する。このファイルはプロジェクトの全てのモジュールを `Require Import` で読み込み、`Redirect "t_k" Print Assumptions t_k.` の 1 行を有する。Redirect は出力をファイル `t_k.out` に保存する（RM-V「Quitting and debugging」）。
3. 各 `WaisoAx_k.v` を `rocq compile ARGS -output-directory OUT` でコンパイルする。`-output-directory` がないと、Redirect は警告「Output directory is unset」を出力した（測定）。ファイルを定理ごとに分割する理由は次の測定の結果である。存在しない名前に Print Assumptions を実行すると「The reference … was not found in the current environment」のエラーになり、同じファイルの後の行は実行されなかった。
4. `rocqchk -silent -o ARGS` で、プロジェクトの全てのモジュールをチェックする。rocqchk はコンパイルした .vo のファイルを型チェックし、成功のときに 0 を、エラーのときに正の終了コードを返す（RM-C「Compiled libraries checker (rocqchk)」）。この終了コードを $e_{\mathrm{chk}}(\delta)$ とする。

### Print Assumptions の出力と公理の集合

Print Assumptions は定理が依存する次の 3 種類の宣言を出力する。

- 公理
- パラメーター
- 変数

依存がないときは「Closed under the global context」を出力する（RM-V「Requests to the environment」）。Admitted は証明を中止し、元の目標を公理として宣言する（RM-P）。測定した出力は次のとおりである。

| 定理の証明 | `t_k.out` の内容 |
|---|---|
| `reflexivity. Qed.` | `Closed under the global context` |
| `Admitted.` | `Axioms:` と `t3 : forall n : nat, n + 0 = n` |
| `Axiom ax : False.` を使用する | `Axioms:` と `ax : False` |
| `#[bypass_check(guard)]` の Fixpoint を使用する | `Axioms:` と `f is assumed to be guarded.` |
| Admitted の補題を使用する | `Axioms:` と、その補題の行 |

`t_k.out` で `Axioms:` の後に続く行には、「名前 : 型」の形の行と「名前 is assumed to be …」の形の行がある。$\mathrm{Ax}(t)$ は前者の行の名前の集合で、$\mathrm{Uc}(t)$ は後者の行の名前の集合である。「名前 is assumed to be …」の行が示すのは、次のどれかのチェックを外した宣言である（RM-V）。

- ガードのチェック
- 正値性のチェック
- 宇宙のチェック

$\mathrm{Ax}(t)$ と $\mathrm{Uc}(t)$ の名前はどちらも論理パスを含まない。

`t_k.out` がないときは $\mathrm{Ax}(t) = \bot$ と記載する。

$\mathrm{Adm}(\delta)$ はプロジェクトの .v のファイルで証明を `Admitted.` で終了する宣言の名前の集合である。アダプターは次の表の 2 個の項目を照合して、この集合を作成する。

| 照合する項目 | コマンド |
|---|---|
| 宣言の名前 | `Theorem`、`Lemma`、`Fact`、`Remark`、`Corollary`、`Proposition`、`Example` |
| 宣言の後で最初に現れる、証明を終了するコマンド | `Qed.`、`Defined.`、`Admitted.` |

### 判定

```math
\psi_{\text{proof}}^{\text{Rocq}}(\delta) = \bigl(\exists t \in \mathrm{Thm}(\delta) :\ \mathrm{Ax}(t) = \bot \ \lor\ \mathrm{Ax}(t) \cap \mathrm{Adm}(\delta) \ne \emptyset \ \lor\ \mathrm{Ax}(t) \not\subseteq \mathrm{Ax}_{\mathrm{perm}}(\delta) \cup \mathrm{Adm}(\delta) \ \lor\ \mathrm{Uc}(t) \ne \emptyset\bigr) \ \lor\ e_{\mathrm{build}}(\delta) \ne 0 \ \lor\ e_{\mathrm{chk}}(\delta) \ne 0
```

測定では rocqchk の `-o` は要約に次の名前を出力した。このときの終了コードは 0 であった。

- 論理パスを含む公理の名前：`W.A.t3`、`W.A.ax`
- チェックを外した宣言の名前：`W.A.f`

conv_proof はこの要約を使用して、$\mathrm{Ax}(t)$ の名前に論理パスを付けてメッセージに記載する。

全ての result の level は error で、line は 1 である。定理の result の file は定理の名前で、$e_{\mathrm{build}}(\delta)$ と $e_{\mathrm{chk}}(\delta)$ の result の file は _CoqProject である。ruleId の値はアダプターが出力する文字列で、次の表のとおりである。

| ruleId | 条件 |
|---|---|
| `Admitted` | $\mathrm{Ax}(t) \cap \mathrm{Adm}(\delta) \ne \emptyset$ |
| `許可にない公理` | $\mathrm{Ax}(t) \setminus \mathrm{Adm}(\delta) \not\subseteq \mathrm{Ax}_{\mathrm{perm}}(\delta)$ |
| `チェックを外した宣言` | $\mathrm{Uc}(t) \ne \emptyset$ |
| `カーネルのチェックの失敗` | $\mathrm{Ax}(t) = \bot$、$e_{\mathrm{build}}(\delta) \ne 0$、$e_{\mathrm{chk}}(\delta) \ne 0$ のどれか |

## ブランチの依存の集合

次の表は 2 本のブランチの $B_i$ に入るコンポーネントである。REQ-11（[syrs.qmd](../../../../common_lang_works/docs/math/process/plans/syrs.qmd)）のリークの判定はこの表を入力にする。

| コンポーネントの種類 | GeoCoq のブランチ | 量化子消去のブランチ |
|---|---|---|
| 翻訳 | $\tau_{\mathrm{Rocq}}$：$\mathrm{T}$ の文を GeoCoq の公理系の言語の文にする | $\tau_{\mathrm{Rocq}}$：$\mathrm{R}$ の文を qe_rcf.v の論理式の項にする |
| 証明 | プロジェクトの .v のファイル | rcf_satP を適用する証明（RC）。rcf_satP は、qe_rcf.v の決定手続きが正しいことを示す補題である |
| チェッカー | Rocq のカーネル（rocq compile）、rocqchk | 左と同じ |
| 公理 | $\bigcup_t \mathrm{Ax}(t) \subseteq \mathrm{Ax}_{\mathrm{perm}}(\delta)$ | 左と同じ |
| ライブラリー | GeoCoq 2.5.0 の Coinc、Axioms、Main と、Rocq の Stdlib | mathcomp、mathcomp-real-closed |
| 処理系 | Rocq 9.1.0（Rocq Platform 2026.07.0）と OCaml 4.14.2 | 左と同じ |
| アダプター | rocq.py、診断と Print Assumptions の正規表現 | 左と同じ |

Rocq のカーネルと rocqchk は 2 本のブランチの両方の $B_i$ に入る。REQ-11 のリークの判定ではこの 2 個は 2 本のブランチが共有するコンポーネントになる。

## テストの設計

テストのプロジェクトは次の 3 個のファイルから成る。

- .v のファイル A.v
- _CoqProject
- comparator.json

_CoqProject は `-Q . W` の行と `A.v` の行を有し、comparator.json の `permitted_axioms` は空である。「測定」の列は同じ形のファイルで得た結果である。

| 番号 | 種類 | A.v の内容 | theorem_names | 期待する result（ruleId、file） | 測定 |
|---|---|---|---|---|---|
| R1 | 合格する証明 | `Theorem t : 1 + 1 = 2. Proof. reflexivity. Qed.` | W.A.t | なし | Closed under the global context |
| R2 | 失敗する証明 | `Theorem t : 1 + 1 = 3. Proof. reflexivity. Qed.` | W.A.t | （`カーネルのチェックの失敗`、_CoqProject）の 2 個と、（`カーネルのチェックの失敗`、W.A.t） | Unable to unify |
| R3 | 未完の証明 | `Theorem t : forall n, n + 0 = n. Proof. Admitted.` | W.A.t | （`Admitted`、W.A.t） | Axioms: と t の行 |
| R4 | 許可にない公理 | `Axiom ax : False.` と `Theorem t : 1 = 2. Proof. destruct ax. Qed.` | W.A.t | （`許可にない公理`、W.A.t）。メッセージは W.A.ax を含む | Axioms: と ax の行 |
| R5 | チェックを外した宣言 | `#[bypass_check(guard)] Fixpoint f (n : nat) : nat := f n.` と `Theorem t : f 0 = f 0. Proof. reflexivity. Qed.` | W.A.t | （`チェックを外した宣言`、W.A.t） | f is assumed to be guarded. |
| R6 | 定理がない | R1 と同じ | W.A.u | （`カーネルのチェックの失敗`、W.A.u） | was not found |
| R7 | ツールがない | R1 と同じ。rocq が roots の下にない | W.A.t | proof.sarif を作成しない。produce() は lint、type、proof を「ツールがない」と報告する | なし |
| R8 | comparator.json がない | R1 と同じ。comparator.json を削除する | なし | proof.sarif を作成しない。produce() は proof を「ツールがない」と報告する | なし |

R2 では A.vo がない。.vo がないモジュールに対して、rocqchk は測定で「Cannot find library … in loadpath」を出力し、終了コード 1 を返した。そのため R2 では $e_{\mathrm{chk}}(\delta) \ne 0$ の result も加わる。

## 確認する点

| 確認する点 | 確認の方法 | 現在の状態 |
|---|---|---|
| 論理パスを含まない名前が 2 個のモジュールで重なるときの照合 | 同じ名前の公理を 2 個のモジュールに置いたテスト | Print Assumptions の名前は論理パスを含まず、rocqchk の要約は論理パスを含む |
| Print Assumptions の型が長いときの折り返し | 型が長い公理のテスト | 測定した型は全て 1 行であった |
| GeoCoq と mathcomp-real-closed の定理が依存する公理 | GeoCoq と qe_rcf の定理に Print Assumptions を実行する | 定理が公理に依存するときは、その公理を `permitted_axioms` に記載し、人間が承認する |
| mathcomp-real-closed のバージョン | Rocq Platform 2026.07.0 のパッケージの一覧 | user-contrib に qe_rcf.vo がある |
| Rocq、GeoCoq、mathcomp-real-closed のライセンス | 各リポジトリーの LICENSE のファイル | 2026-12-01 の時点で確認していない |

## Change history

| バージョン | 日付 | 変更 |
|---|---|---|
| 1 | 2026-12-01 | 最初のバージョン。TMB-SDP の変更 H1 の設計と、Rocq 9.1.0 で測定した結果を記載した |
| 2 | 2026-12-02 | 見出しを ISO/IEC/IEEE 15289:2019 7.2 の項目名にした。証明系の系統はブランチと記載した。構成要素はコンポーネントと記載した。カーネルやチェッカーによる確認はチェックと記載した |
