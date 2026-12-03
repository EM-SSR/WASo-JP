# Software のアダプターの仕様：Lean の証明のチェック

## Scope

このドキュメントは Lean のアダプターが行う証明のチェックを規定する。節「C++ のカーネルによるチェック」は C++ のカーネルのブランチを、節「独立なカーネル」は Lean4Lean と nanoda_lib のブランチを扱う。

TMB-SDP はツイ数幾何を改訂する開発計画（[sdp.qmd](../../../../common_lang_works/docs/math/process/plans/sdp.qmd)）の識別番号である。節「独立なカーネル」の方法は TMB-SDP の変更 H5 に該当する。その対象は [branches.md](../../../../common_lang_works/docs/math/process/formalization/branches.md) の Lean4Lean と nanoda_lib の 2 本のブランチである。

## Notation for description

記号は [languages.md](languages.md) の記号である。「測定」は 2026-12-01 にこのコンピューターで行った測定を指す。「（仮説）」を付けた文はドキュメントと測定のどちらでも確認していない。

## References

| 略称 | ドキュメント | 使用した箇所 |
|---|---|---|
| LX | [lean4export の README](https://github.com/leanprover/lean4export) | 節「How to Run」、NDJSON の形式 |
| L4L | [lean4lean の README](https://github.com/digama0/lean4lean) | 節「Running」の引数 |
| NA | [nanoda_lib の README](https://github.com/ammkrn/nanoda_lib) | 構成のファイルのキー |
| RN | [Lean 4.35.0 のリリースノート](https://lean-lang.org/doc/reference/4.36.0/releases/v4.35.0/) | lake check、`--paranoid`、leanchecker の `--from-export` |
| SDP | [sdp.qmd](../../../../common_lang_works/docs/math/process/plans/sdp.qmd) | TMB-SDP の変更 H5 |
| BR | [branches.md](../../../../common_lang_works/docs/math/process/formalization/branches.md) | 対象の 2 本のブランチ、ブランチのコンポーネントの表 |
| SyRS | [syrs.qmd](../../../../common_lang_works/docs/math/process/plans/syrs.qmd) | REQ-11 のリークの判定 |
| LG | [languages.md](languages.md) | 記号、ツールがないときの判定の値 |
| SL | [software-languages](../survey/software-languages.md) | エラボレーターと sorryAx |
| 15289 | ISO/IEC/IEEE 15289:2019、Content of life-cycle information items (documentation) | 7.2（Description、Generic content）の項目名（scope、notation for description、references、glossary、change history）をこのドキュメントの見出しに使用した。7.2 の本文は WAISO のデータにない（仮説）。JIS X 0171:2020 は 15289 の 2019 年より前の規格を翻訳したものである。そのため、見出しには 15289:2019 の英語の原文を使用した |

## Glossary

| 略語 | 元の用語 |
|---|---|
| NDJSON | newline-delimited JSON。1 行に 1 個の JSON の値を記載する形式 |
| SARIF | Static Analysis Results Interchange Format。静的解析の結果の形式 |

## C++ のカーネルによるチェック

Lean のエラボレーターはソースの構文をカーネルがチェックする項に変換する。この変換をエラボレートと呼ぶ。エラボレーターは `sorry` と未完の証明を公理 `sorryAx` に変換する（[software-languages](../survey/software-languages.md) の Lean の行）。

$\mathrm{Thm}(\delta)$ はプロジェクトのルートの comparator.json の `theorem_names` である。$\mathrm{Ax}_{\mathrm{perm}}(\delta)$ は同じファイルの `permitted_axioms` である。comparator.json がないとき、アダプターは $\mathrm{Thm}(\delta)$ を読み込めない。このとき、アダプターは proof.sarif を作成しない。判定の値は情報不足になる（[languages.md](languages.md)「ツールがないときの判定の値」の式の最後の行）。

アダプターは、$\mathrm{Thm}(\delta)$ の定理ごとに `#print axioms` を記載したファイルを作成し、`lake env lean` で実行する。ファイルはプロジェクトの全てのモジュールを import する。$\mathrm{Ax}(t)$ は定理 $t$ が依存する公理の集合で、アダプターは出力の次の 2 種類の行からこれを読み込む。

- 「'名前' depends on axioms: [公理, …]」の行。括弧の中の公理の集合が $\mathrm{Ax}(t)$ である。括弧の中は長いと改行で折り返される。
- 「'名前' does not depend on any axioms」の行。$\mathrm{Ax}(t) = \emptyset$ である。

名前は「'」を含むことがある（例えば add_comm'）。出力に定理 $t$ の行がないとき、$\mathrm{Ax}(t) = \bot$ と記載する。$\mathrm{Ax}_0 = \{\texttt{propext},\ \texttt{Classical.choice},\ \texttt{Quot.sound}\}$ は Lean の標準の公理である（仮説）。

```math
\psi_{\text{proof}}^{\text{Lean}}(\delta) = \bigl(\exists t \in \mathrm{Thm}(\delta) :\ \mathrm{Ax}(t) = \bot \ \lor\ \texttt{sorryAx} \in \mathrm{Ax}(t) \ \lor\ \mathrm{Ax}(t) \not\subseteq \mathrm{Ax}_0 \cup \mathrm{Ax}_{\mathrm{perm}}(\delta)\bigr) \ \lor\ e_{\mathrm{build}}(\delta) \ne 0
```

$e_{\mathrm{build}}(\delta)$ は `lake build` の終了コードである。`lake build` は全てのモジュールをエラボレートし、宣言を Lean のカーネルにチェックさせる。アダプターは `lake check` と `lake comparator` を使用しない。$\mathrm{conv}_{\text{Lean}}(\text{proof})$ は条件を満たした定理ごとに 1 個の SARIF の result を作成し、$e_{\mathrm{build}}(\delta) \ne 0$ のときに 1 個の result を追加する。result の ruleId は次のどれかである。

| ruleId | 条件 |
|---|---|
| `sorryAx` | $\texttt{sorryAx} \in \mathrm{Ax}(t)$ |
| `許可にない公理` | $\mathrm{Ax}(t) \not\subseteq \mathrm{Ax}_0 \cup \mathrm{Ax}_{\mathrm{perm}}(\delta)$ |
| `カーネルのチェックの失敗` | $\mathrm{Ax}(t) = \bot$ か、$e_{\mathrm{build}}(\delta) \ne 0$ |

## 独立なカーネル

この節は Lean の証明を C++ のカーネルとは別のカーネルでチェックする方法を規定する。Lean4Lean と nanoda_lib の 2 本のブランチは C++ のカーネルのブランチと同じ環境を別のカーネルでチェックする。

### ツールと測定した事実

2026-12-01 の時点で、Lean 4.36.0 のツールチェーンに含まれる bin ディレクトリーには次のチェッカーとエクスポーターがある。

- leanexport：lean4export 3.1.0。出力の形式のバージョンも 3.1.0 である
- lean4lean
- nanoda_bin：0.4.17
- leanchecker、leanchecker-paranoid、con-leche、con-ron

`lake check --paranoid` は Lean のカーネルに加えてこれらのチェッカーを全て実行する（RN）。lake check はプロジェクトを bubblewrap（bwrap）のサンドボックスの中でビルドしてエクスポートする。bwrap がなければ、lake check は終了コード 2 で終了する（`lake help check`）。bwrap は Linux のツールで、2026-12-01 の時点でこのコンピューター（Windows）の PATH になかった。そのため、アダプターは lake check を使用せず、各チェッカーを直接実行する。

### アダプター

アダプター lean4lean と nanoda はモジュール lean_kernels.py にある。次の 4 個は Lean のアダプターと同じである。

- 拡張子の集合
- $\mathrm{cap}$
- $U$
- $\mathrm{map}$

proof のほかの量は全て ⊥ である。次の 3 個は節「C++ のカーネルによるチェック」の記号である。

- $\mathrm{Thm}(\delta)$
- $\mathrm{Ax}_{\mathrm{perm}}(\delta)$
- $\mathrm{Ax}_0$

$M_1, \dots, M_n$ はプロジェクトの全てのモジュールを表す。

| アダプター | run_proof のコマンド | ツールの出力 |
|---|---|---|
| 2 個に共通 | `lake build` と `lake env leanexport M_1 … M_n` | 終了コード $e_{\mathrm{build}}$、$e_{\mathrm{exp}}$ と、OUT/export.ndjson |
| nanoda | `nanoda_bin OUT/nanoda.json` | 終了コード $e_{\mathrm{nan}}$ と、標準出力 |
| lean4lean | モジュール $M$ ごとに `lake env lean4lean --fresh --verbose M` | 終了コード $e_{\mathrm{l4l}}(M)$ と、標準出力 |

### エクスポートと公理の集合

leanexport はモジュールの環境を NDJSON の形式で標準出力に出力する（LX）。1 行目は meta の行で、エクスポーターと形式のバージョンを記載する。2026-12-01 に Init.Prelude をエクスポートした出力は 65,406 行で、次の種類の行があった。

- 名前の行（キー `in`）、宇宙の行（`il`）、式の行（`ie`）
- 宣言の行（`thm`、`def`、`opaque`、`axiom`、`inductive`、`quot`）。キー `name` の値は名前の行の番号である

$\mathrm{Thm}(E)$ と $\mathrm{Axm}(E)$ はエクスポート $E$ の `thm` と `axiom` の行の名前の集合である。$\mathrm{consts}(d)$ は宣言の行 $d$ の式が `const` で参照する名前の集合である。

```math
\mathrm{reach}(t) = \mu S.\ \{t\} \cup \bigcup_{d \in S} \mathrm{consts}(d), \qquad
\mathrm{Ax}_E(t) = \mathrm{reach}(t) \cap \mathrm{Axm}(E)
```

### nanoda

nanoda_bin は構成の JSON のファイルを 1 個の引数として受け取る（NA）。アダプターは次の値の構成を作成する。

| キー | 値 |
|---|---|
| export_file_path | OUT/export.ndjson |
| permitted_axioms | $\mathrm{Ax}_0 \cup \mathrm{Ax}_{\mathrm{perm}}(\delta)$ |
| unpermitted_axiom_hard_error | false |
| nat_extension、string_extension | true |
| print_success_message | true |

unpermitted_axiom_hard_error が true なら、許可にない公理の宣言がエクスポートにあるとき nanoda はチェックを中止する。false なら、許可にない公理を使用する宣言が失敗する（NA）。Init.Prelude のエクスポートは sorryAx を宣言する。そのため、2026-12-01 の測定では true の構成は終了コード 1 で終了した。このときの出力は「Error: export file declares unpermitted axiom "sorryAx"」であった。false の構成は「Checked 2120 declarations with no typechecker errors」を出力し、終了コード 0 で終了した。

### Lean4Lean

lean4lean の引数は `[--fresh] [-v|--verbose] [--compare] [MOD]` である。`--fresh` はモジュールと全ての import を最初からチェックする。`--verbose` は各宣言の名前を、その宣言を環境へ追加する前に出力する（L4L）。$\mathrm{Decl}_{\mathrm{l4l}}$ は `--verbose` が出力した名前の集合である。

2026-12-01 の測定では、lean4lean は問題ごとに「lean4lean found a problem in M:」の行と問題の行を出力し、終了コード 1 で終了した。ツールチェーンに付属する lean4lean は、同じツールチェーンにある Init.Prelude の .olean を「incompatible header」のために読み込めなかった。

### 判定

```math
\psi_{\text{proof}}^{\text{nanoda}}(\delta) = e_{\mathrm{build}} \ne 0 \ \lor\ e_{\mathrm{exp}} \ne 0 \ \lor\ e_{\mathrm{nan}} \ne 0 \ \lor\ \exists t \in \mathrm{Thm}(\delta) :\ t \notin \mathrm{Thm}(E) \ \lor\ \texttt{sorryAx} \in \mathrm{Ax}_E(t) \ \lor\ \mathrm{Ax}_E(t) \not\subseteq \mathrm{Ax}_0 \cup \mathrm{Ax}_{\mathrm{perm}}(\delta)
```

```math
\psi_{\text{proof}}^{\text{l4l}}(\delta) = e_{\mathrm{build}} \ne 0 \ \lor\ e_{\mathrm{exp}} \ne 0 \ \lor\ \exists M :\ e_{\mathrm{l4l}}(M) \ne 0 \ \lor\ \exists t \in \mathrm{Thm}(\delta) :\ t \notin \mathrm{Decl}_{\mathrm{l4l}} \ \lor\ \texttt{sorryAx} \in \mathrm{Ax}_E(t) \ \lor\ \mathrm{Ax}_E(t) \not\subseteq \mathrm{Ax}_0 \cup \mathrm{Ax}_{\mathrm{perm}}(\delta)
```

result の ruleId は、節「C++ のカーネルによるチェック」の表の 3 個に `エクスポートの失敗` を加えた 4 個である。全ての result の level は error である。ruleId の値はアダプターが出力する文字列である。

| ruleId | 条件 | file |
|---|---|---|
| `sorryAx` | $\texttt{sorryAx} \in \mathrm{Ax}_E(t)$ | 定理の名前 |
| `許可にない公理` | $\mathrm{Ax}_E(t) \not\subseteq \mathrm{Ax}_0 \cup \mathrm{Ax}_{\mathrm{perm}}(\delta)$ | 定理の名前 |
| `カーネルのチェックの失敗` | $e_{\mathrm{build}} \ne 0$ | lakefile |
| `カーネルのチェックの失敗` | nanoda で、$e_{\mathrm{nan}} \ne 0$ | lakefile |
| `カーネルのチェックの失敗` | lean4lean で、$e_{\mathrm{l4l}}(M) \ne 0$ | モジュール $M$ |
| `カーネルのチェックの失敗` | nanoda で $t \notin \mathrm{Thm}(E)$、lean4lean で $t \notin \mathrm{Decl}_{\mathrm{l4l}}$ | 定理の名前 |
| `エクスポートの失敗` | $e_{\mathrm{exp}} \ne 0$ | lakefile |

## Lean4Lean と nanoda_lib のブランチの依存の集合

次の表は 2 本のブランチの $B_i$ に入るコンポーネントである。REQ-11（[syrs.qmd](../../../../common_lang_works/docs/math/process/plans/syrs.qmd)）のリークの判定はこの表を入力にする。

| コンポーネントの種類 | Lean4Lean のブランチ | nanoda_lib のブランチ |
|---|---|---|
| 翻訳 | $\tau_{\mathrm{Lean}}$ | $\tau_{\mathrm{Lean}}$ |
| 証明 | $\pi_{\mathrm{Lean}}$ | $\pi_{\mathrm{Lean}}$ |
| チェッカー | lean4lean と、それをコンパイルした Lean のコンパイラー | nanoda_bin 0.4.17（Rust）と、Nat と String の拡張 |
| 入力 | .olean のファイル | leanexport 3.1.0 の出力 |
| 公理 | $\mathrm{Ax}_E(t) \subseteq \mathrm{Ax}_0 \cup \mathrm{Ax}_{\mathrm{perm}}(\delta)$ | 左と同じ |
| ライブラリー | Mathlib | Mathlib |
| アダプター | lean_kernels.py、leanexport 3.1.0（$\mathrm{Ax}_E$ の計算） | lean_kernels.py |

Lean4Lean のブランチは $\mathrm{Ax}_E$ の計算に leanexport を使用する。そのため、このブランチの $B_i$ は、branches.md の表のコンポーネントに leanexport を加えた集合になる。

## 独立なカーネルのテストの設計

テストのプロジェクトは次の 3 個から成る。

- lakefile
- モジュール W.A
- comparator.json

comparator.json の `permitted_axioms` は空である。期待する result は、表に「nanoda では」「lean4lean で」と記載した違いを除き、2 個のアダプターの proof.sarif で共通である。

| 番号 | 種類 | W.A の内容 | theorem_names | 期待する result（ruleId、file） |
|---|---|---|---|---|
| L1 | 合格する証明 | `theorem t : 1 + 1 = 2 := rfl` | W.A.t | なし |
| L2 | 失敗する証明 | `theorem t : 1 + 1 = 3 := rfl` | W.A.t | （`カーネルのチェックの失敗`、lakefile）を含む |
| L3 | 未完の証明 | `theorem t : 1 + 1 = 3 := by sorry` | W.A.t | （`sorryAx`、W.A.t）。nanoda では（`カーネルのチェックの失敗`、lakefile）も加わる |
| L4 | 許可にない公理 | `axiom ax : False` と `theorem t : 1 = 2 := ax.elim` | W.A.t | （`許可にない公理`、W.A.t）。nanoda では（`カーネルのチェックの失敗`、lakefile）も加わる |
| L5 | 定理がない | L1 と同じ | W.A.u | （`カーネルのチェックの失敗`、W.A.u） |
| L6 | ツールがない | L1 と同じ。nanoda_bin が PATH にない | W.A.t | nanoda は proof.sarif を作成しない。produce() は proof を「ツールがない」と報告する |
| L7 | .olean を読み込めない | L1 と同じ。2026-12-01 のこのコンピューターの状態 | W.A.t | lean4lean で（`カーネルのチェックの失敗`、W.A） |

## 確認する点

| 確認する点 | 確認の方法 | 現在の状態 |
|---|---|---|
| ツールチェーンの lean4lean が .olean を読み込めない原因 | `lake check --paranoid` が lean4lean を呼び出すときの引数 | 2026-12-01 の測定では「incompatible header」になった。この状態では、Lean4Lean のブランチの判定は全て失敗になる |
| lean4lean の `--verbose` の出力の形 | L1 の出力 | L4L によれば、宣言の名前を出力する |
| 失敗のときの nanoda の出力の形 | L3 と L4 の出力 | 測定したのは、構成のエラーの出力と成功の出力である |
| nat_extension と string_extension を有効にする必要性 | Mathlib の環境で、2 個の値を変えて nanoda を実行する | NA によれば、2 個の拡張の既定値は無効である |
| Lean4Lean のブランチの $B_i$（branches.md の表）に leanexport を追加するか | branches.md の表の行 | この設計では、$\mathrm{Ax}_E$ の計算に leanexport を使用する |
| con-leche と con-ron をブランチに追加するか | `con-leche --help` の記載 | 2 個とも Lean 4.36.0 のツールチェーンにある |
| lean4lean と nanoda_lib のライセンス | 各リポジトリーの LICENSE のファイル | 2026-12-01 の時点で確認していない |

## Change history

| バージョン | 日付 | 変更 |
|---|---|---|
| 1 | 2026-11-30 | 最初のバージョン。[languages.md](languages.md) から Lean の証明のチェックの節を移した |
| 2 | 2026-12-01 | TMB-SDP の変更 H5 の設計として、節「独立なカーネル」を追加した |
| 3 | 2026-12-02 | 見出しを ISO/IEC/IEEE 15289:2019 7.2 の項目名にした。証明系の系統はブランチと記載した。構成要素はコンポーネントと記載した。カーネルやチェッカーによる確認はチェックと記載した |
