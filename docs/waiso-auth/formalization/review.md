# WAISO-Auth の審査の定式化

## 範囲

このファイルは、auth が有する、分野によらない審査の式を規定する。許諾とコンテクストの組立ての節は、審査で LLM（大規模言語モデル）のエディターとジャッジに規則を見せる条件を規定する。記号は [README.md](README.md) の表による。式は、次の節で規定する。

- 判定の値と所見
- 成果物が記載するしきい値
- 分類と扱い
- 判定者と担当の独立
- 成熟度で変わる判定者
- 反論で落とす所見
- レビューを通る条件
- 許諾
- コンテクストの組立て

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [README.md](README.md) | 記号の表 |
| [generalization.md](../generalization.md) | 一般化した問題、所見の分類と扱い、判定者の分類の方法、コンテクストの組立て |
| [decisions.md](../decisions.md) | 決定 10〜12、19、41、42、55、57 |
| [tree.md](tree.md) | 成果物の型と、適用する規則 |
| [management/formalization.md](../management/formalization.md) | テーラリングと、テーラリングの表の値 $x(\delta, k)$。TPL の JSON |
| [docs/organize/formalization.md](../../organize/formalization.md) | 工程のモデルと成果物の表 |
| [profiles/generalization.md](../profiles/generalization.md) | 出典にしきい値がない量 |
| [survey/conformity-assessment.md](../survey/conformity-assessment.md) | 認証機関が保持する記録 |
| [cad/formalization.md](../cad/formalization.md) | 解析の報告書の工程と成果物 |

## 判定の値と所見

判定の値は 5 値である（決定 11）。$\eta(q, \delta) = P$ の規則では、検査の結果で値を決定する。$\eta(q, \delta)$ は「成熟度で変わる判定者」の節で規定する。$Q_{\mathrm{aes}}$ の外の規則では、$\eta(q, \delta) = \eta^{\circ}(q)$ である。$\mathit{out}_q(\delta)$ は、検査 $\mathit{check}(q)$ の行のうち、種類が $\theta_q$ の kinds に入る行である。

```math
z_q(\delta) = \begin{cases}
\text{対象外} & y(q) \cap \mathrm{type}(\delta) = \emptyset \\
\text{情報不足} & \text{判定に必要な値が } \delta \text{ にない} \\
\text{違反} & \mathit{out}_q(\delta) \ne \emptyset \\
\text{合格} & \text{それ以外}
\end{cases}
```

$\eta(q, \delta) = L$ の規則では、$z_q(\delta)$ の値をエディターが返す。$\eta(q, \delta) = H$ の規則では、人間が決定するまで $z_q(\delta) = \text{人の確認}$ である。$f$、$\mathcal{F}_0$、$\mathcal{F}$ は、[generalization.md](../generalization.md)「一般化した問題」の式による。証拠は、第三者が判定を繰り返せる値を有する（[conformity-assessment](../survey/conformity-assessment.md)「認証機関が保持する記録」）。$H(\delta)$ は、ファイルの内容のハッシュ値で、ハッシュ関数 SHA-256（Secure Hash Algorithm 2 の 256 ビット版）で計算する。auth は、レビューの前に、所見を $\Sigma$ へ記載する。

```math
\mathrm{ev}(f) = \bigl(\mathit{path},\ H(\delta),\ \mathit{location},\ \mathit{value},\ \theta_q,\ \mathit{tool},\ \mathit{version}\bigr)
```

## 成果物が記載するしきい値

出典にしきい値がない量の規則では、成果物 $\delta$ が評価の前にしきい値 $\theta_q(\delta)$ を記載する（決定 42）。量の一覧は、[profiles/generalization.md](../profiles/generalization.md)「出典にしきい値がない量」の $\Theta^{\varnothing}_d$ にある。

### 規則の表のパラメーターの列

規則の表の「パラメーター」の列は、$\theta_q$ を JSON で有する。成果物がしきい値を記載する規則では、この JSON に次の 3 個のキーを置く。

| キー | 値 | 記号 |
|---|---|---|
| threshold | 文字列 artifact | しきい値を成果物が記載することを表す値 |
| compare | 文字列 <= か >= | $\bowtie_q \in \{\le,\ \ge\}$ |
| tolerance | 0 以上の数 | $\epsilon_q$ |

```math
Q^{\varnothing} = \{\, q : \theta_q.\mathtt{threshold} = \mathtt{artifact} \,\}, \qquad
q \in Q^{\varnothing} \Rightarrow \eta^{\circ}(q) = P \ \land\ \mathrm{Fmt}(y(q)) \subseteq \{\text{qmd},\ \text{markdown},\ \text{TPL の JSON}\}
```

$\mathrm{Fmt}(y(q))$ は、対象の型のファイルの形式の集合である。TPL の JSON は、管理システムがタスクの計画を出力する .plan.json のファイルである（[management/formalization.md](../management/formalization.md)「成果物の形式と型」）。$Q^{\varnothing}$ の規則は、YAML のヘッダーを有する qmd か markdown の成果物と、TPL の JSON にだけ適用する。CSS や評価のログのような、ヘッダーを有しないファイルの値は、そのファイルを記録に挙げた評価の報告書で判定する。

### 成果物の YAML のヘッダー

成果物 $\delta$ は、YAML のヘッダーの欄 thresholds と results に、規則の ID ごとに値を記載する。

| 欄 | 形 | 記号 |
|---|---|---|
| thresholds.ID.value | 数 | $\theta_q(\delta)$ |
| thresholds.ID.written | 日付（YYYY-MM-DD） | $t_\theta(\delta)$。しきい値を記載した日付 |
| results.ID.value | 数 | $v_q(\delta)$。成果物が記載した値 |
| results.ID.records | パスの列 | $\mathrm{rec}_q(\delta)$。予測と判定の記録のファイル。パスは $\delta$ のディレクトリーからの相対パスである |
| results.ID.evaluated | 日付（YYYY-MM-DD） | $t_{\mathrm{eval}}(\delta)$。評価の記録の最初の日付 |

ID は、規則の表の ID の列の値である。TPL の JSON は、最上位のキー thresholds と results に、この表と同じキーで値を記載する。例えば、規則 NW-ECE-01 の欄は、次のように記載する。

```yaml
thresholds:
  NW-ECE-01:
    value: 0.05
    written: 2026-11-20
results:
  NW-ECE-01:
    value: 0.043
    records: [logs/ece.json]
    evaluated: 2026-11-21
```

### しきい値と記録による判定

検査 $\mathit{check}(q)$ は、$\delta$ と $\theta_q$ を受け取り、$\mathrm{rec}_q(\delta)$ から計算した値を value に有する行を 1 行返す。この値を $\hat v_q(\delta)$ と記載する。判定の値は、決定 11 の 5 値から次のように選択する。この式は、profiles/generalization.md「出典にしきい値がない量」の式に、対象外の場合と欄の名前を追加した式である。

```math
\mathrm{lack}_q(\delta) \iff
\theta_q(\delta),\ t_\theta(\delta),\ v_q(\delta),\ t_{\mathrm{eval}}(\delta) \text{ のどれかがない} \ \lor\
\mathrm{rec}_q(\delta) = \emptyset \ \lor\
\exists p \in \mathrm{rec}_q(\delta) :\ p \text{ のファイルがない}
```

```math
q \in Q^{\varnothing} :\quad z_q(\delta) = \begin{cases}
\text{対象外} & y(q) \cap \mathrm{type}(\delta) = \emptyset \\
\text{情報不足} & \mathrm{lack}_q(\delta) \\
\text{違反} & \lvert v_q(\delta) - \hat v_q(\delta) \rvert > \epsilon_q \ \lor\ \lnot\bigl(\hat v_q(\delta) \bowtie_q \theta_q(\delta)\bigr) \ \lor\ t_\theta(\delta) > t_{\mathrm{eval}}(\delta) \\
\text{合格} & \text{それ以外}
\end{cases}
```

違反の条件の 3 個の項は、順に次の条件である。

- 成果物が記載した値と、記録から計算した値の差が、許容幅を超える。
- 記録から計算した値が、しきい値を満たさない。
- しきい値を、評価の記録の最初の日付より後に記載した。

記録の条件と違反の条件は、profiles/generalization.md で仮説とした条件である。$Q^{\varnothing}$ の規則の所見では、証拠 $\mathrm{ev}(f)$ の $\theta_q$ の項に、次の値を記載する。

- $\theta_q$ の JSON
- $\theta_q(\delta)$ と $t_\theta(\delta)$
- $v_q(\delta)$ と $t_{\mathrm{eval}}(\delta)$

## 分類と扱い

分類 $\chi$ は、ISO/IEC 17021-1（マネジメントシステムを審査し認証する機関への要求事項。以下 17021-1）の 4 区分で、[generalization.md](../generalization.md)「所見の分類と扱い」の式で決定する（決定 10）。$Q^{\mathrm{maj}}_d = \{q : \mathrm{maj}(q) = 1\}$ である。同じ規則の軽微な不適合が $n_q$ 件以上なら、それらを全て重大な不適合にする。

```math
\#\{\, f \in \mathcal{F}(\delta) : q(f) = q,\ \chi(f) = \text{軽微な不適合} \,\} \ge n_q
\ \Rightarrow\ \chi(f) := \text{重大な不適合}
```

$\mathrm{maj}(q) = 1$ は、違反が成果物の意図した結果を損なう規則に付ける（17021-1 の 3.12、決定 19）。規則の版 1 を記載するライターが、規則ごとに $\mathrm{maj}(q)$ を理由と共に付ける。人間が、その $\mathrm{maj}(q)$ の値を承認する。決定 19 は、$n_q$ の値を規定しない。そのため、$n_q$ も同じライターが規則ごとに理由と共に記載する。人間が、その値を承認する。

$\mathrm{act}(f)$ と $\mathrm{submit}(\delta)$ は、[generalization.md](../generalization.md) の式による。その式では、重大と軽微が差戻しに、懸念事項が注意になる（決定 10）。情報不足と人の確認の所見は、懸念事項である。「改善の機会」は、審査から出ない。$\mathrm{maj}(q) = 0$ の規則の扱いは、WAISO の決定 7 の $\mathrm{act}(q)$ と同じ値になる。

## 判定者と担当の独立

判定者は、規則の範囲で決定される（[generalization.md](../generalization.md)「判定者の分類の方法」）。

```math
r(q) = S \iff \eta^{\circ}(q) = P, \qquad r(q) \in \{W', N, F\} \Rightarrow \eta^{\circ}(q) \in \{L,\ H,\ \mathrm{LH}\}
```

$\eta(q, \delta) = L$ の規則は、2 段で判定する。1 段目では、プログラムが候補を拾う。2 段目では、検閲の回のエディター $j_{k, r(q)}$ が候補を判定する。エディターは 1 体で、ライターと同じモデルと別のコンテクストを有する（決定 12）。

```math
\#\{\, j : j \text{ が } q \text{ を判定する} \,\} = 1, \qquad
\iota(j_{k,c}) \ne \iota(\text{ライター}), \qquad
\iota(\text{ジャッジ}) \notin \{\, \iota(j_{k,c}) \,\}
```

担当は、次のとおりである（[generalization.md](../generalization.md)「評価、レビュー、決定の担当」）。

- 評価：エディター
- 反論のレビュー：ジャッジ
- 決定：人間

## 成熟度で変わる判定者

美しさ、分かりやすさ、色の調和の規則では、人間とエディターの両方が評定できる。最終成果物では、人間だけが判定する。途中の成果物では、人間の評定は任意で、工程は人間の評定を待たない（決定 41）。

### 規則の表の判定者の列

これらの規則の集合 $Q_{\mathrm{aes}}$ は、規則の表の「判定者」の列に LH と記載した規則である。

```math
Q_{\mathrm{aes}} = \{\, q : \eta^{\circ}(q) = \mathrm{LH} \,\}, \qquad
q \in Q_{\mathrm{aes}} \Rightarrow r(q) \ne S
```

### 最終成果物

最終成果物は、成果物の表の成熟度で決定する。成果物の表は、organize が有する成果物の行の表である（[docs/organize/formalization.md](../../organize/formalization.md)「工程のモデル」）。成果物のファイル $\delta$ に該当する行は、パス $p$ が $\delta$ のパスに一致する行である。成熟度は $\mathcal{M}_\mu = (\text{Initial}, \text{Preliminary}, \text{Baseline}, \text{Updated}, \text{Final})$ の順に進む。

$k^{*}_d$ は、分野 $d$ で、今の工程を完了するレビューである。$\bar\mu(\delta)$ は、$\delta$ の目標の成熟度である。承認した成果物では、$\bar\mu(\delta)$ は承認した成熟度 $\hat\mu(\delta)$ である。ほかの成果物では、$\bar\mu(\delta)$ は現在のレビューで求める成熟度である。

```math
k^{*}_d = \min\{\, k \in \Phi_d : \lnot\,\mathrm{pass}_d(k) \,\}, \qquad
\bar\mu(\delta) = \begin{cases}
\hat\mu(\delta) & \sigma(\delta) = \text{承認} \\
\mu^{*}(\delta, k^{*}_d) & \sigma(\delta) \ne \text{承認} \ \land\ \mu^{*}(\delta, k^{*}_{d}) \text{ がある}
\end{cases}
```

```math
\mathrm{fin}(\delta) \iff \bar\mu(\delta) = \text{Final}
```

次の二つのどちらかのとき、$\bar\mu(\delta)$ はない。

- $\delta$ に該当する行がない。
- $\delta$ を承認しておらず、$\mu^{*}(\delta, k^{*}_d)$ がない。

$\bar\mu(\delta)$ がない $\delta$ は、途中の成果物である。ECSS（欧州宇宙標準化協力機構）のモデルでは、成果物は $\varphi(\delta)$ のレビューで最終成果物になり、その前は途中の成果物である。承認していない $\delta$ では、$\mathrm{pass}_d$ の式の括弧の中が偽になり、$\delta$ の判定の値は $\mathrm{pass}_d$ に効かない。承認した $\delta$ では、$\bar\mu(\delta)$ は $k^{*}_d$ によらない。そのため、$k^{*}_d$ と $\mathrm{fin}$ の式は循環しない。全てのレビューを通ったときは $k^{*}_d$ がなく、承認していない $\delta$ の $\bar\mu(\delta)$ もない。

### 判定者を決定する式

$z^{H}_q(\delta)$ は、人間が管理 GUI（グラフィカルユーザーインターフェース）で、規則 $q$ とファイルの SHA-256 $H(\delta)$ の組に決定した判定の値である。$\delta$ を書き換えると $H(\delta)$ が変わり、前の $z^{H}_q$ はなくなる。$Q_{\mathrm{aes}}$ の規則の判定者 $\eta(q, \delta)$ は、次の式で決定する。

```math
\eta(q, \delta) = \begin{cases}
\eta^{\circ}(q) & q \notin Q_{\mathrm{aes}} \\
H & q \in Q_{\mathrm{aes}} \ \land\ \bigl(\mathrm{fin}(\delta) \lor z^{H}_q(\delta) \text{ がある}\bigr) \\
L & q \in Q_{\mathrm{aes}} \ \land\ \lnot\,\mathrm{fin}(\delta) \ \land\ z^{H}_q(\delta) \text{ がない}
\end{cases}
```

$\eta(q, \delta) = H$ のとき、$z_q(\delta) = z^{H}_q(\delta)$ で、$z^{H}_q(\delta)$ がなければ人の確認である。$\eta(q, \delta) = L$ のとき、$z_q(\delta)$ はエディターが返す。したがって、途中の成果物では、人間が評定すれば人間の値を使用し、評定しなければエディターの値を使用する。最終成果物では、人間が判定するまで判定の値は人の確認である。

### 提出とレビューへの影響

人の確認の所見は懸念事項で、扱いは注意である。そのため、$\mathrm{submit}(\delta)$ は人間の評定を待たない。途中の成果物の $Q_{\mathrm{aes}}$ の規則はエディターが判定するので、$\mathrm{pass}_d(k)$ も人間の評定を待たない。最終成果物では、$Q_{\mathrm{aes}}$ の規則の全てに人間の判定があることを、レビューを通る条件に追加する。

```math
\mathrm{hum}(\delta) \iff \Bigl(\mathrm{fin}(\delta) \Rightarrow \forall q \in Q_{\mathrm{aes}} \cap Q(\delta) :\ z^{H}_q(\delta) \text{ がある}\Bigr)
```

人間の判定が違反で、規則の水準が $\ell(q) \ge \text{無料}$ のとき、その所見は不適合になる。不適合の所見の扱いは差戻しである。このとき $\mathrm{submit}(\delta)$ は偽になる。

## 反論で落とす所見

$\mathcal{R}(\delta)$ は、[generalization.md](../generalization.md)「誤った指摘を落とす仕組み」の式で決定する。$\eta = P$ の所見は、人間が理由付きの除外を $\theta_q$ に追加して承認すると、次の検査で $\mathit{out}_q$ から消える。$\eta = L$ の所見への反論は、`waso_rebut` でジャッジに 1 回出す。$\eta = H$ の所見は、管理 GUI で人間が決定する。

## レビューを通る条件

通る条件は、organize の P-3 に、次の項と前提を追加した式である。

- $\hat\mu$、$\mathrm{submit}$、$\hat\nu$、$\mathrm{hum}$ の四つの項
- テーラリングの前提

テーラリング（tailoring）は、規格の要求を見直し、要求ごとにプロジェクトで適用するかどうかを表に記載する手続である（ECSS-E-ST-40C Rev.1 の附属書 S.1）。$x(\delta, k) \in \{0, 1\}$ は、この表の値である。成果物 $\delta$ をレビュー $k$ に提出する要求をテーラリングで外したとき、値は 1 である（決定 55、[management/formalization.md](../management/formalization.md)「テーラリング」）。MG（マネジメントのプロファイル）以外の分野では、全ての $\delta$ と $k$ で $x(\delta, k) = 0$ である。$\hat\mu(\delta)$ は承認したときの成熟度、$\mu^{*}(\delta, k)$ はレビュー $k$ で求める成熟度である。$\hat\nu(\delta)$ は、次の条件を満たす最大の $i$ である。条件は、米国食品医薬品局（FDA）が 2023 年に公表した指針で、手順 1〜$i$ の記録の規則が全て合格になることである。$\nu(\delta, k)$ は、解析の報告書では [cad/formalization.md](../cad/formalization.md)「工程と成果物」の式で決定され、ほかの成果物では $0$ である。$\mathrm{hum}(\delta)$ は「成熟度で変わる判定者」の節の式である。

```math
\mathrm{pass}_d(k) \iff \forall \delta \in \Delta_d :\ \bigl(\mu^{*}(\delta, k) \text{ がある} \land x(\delta, k) = 0\bigr) \Rightarrow
\bigl(\sigma(\delta) = \text{承認} \land \hat\mu(\delta) \ge \mu^{*}(\delta, k) \land \mathrm{submit}(\delta) \land \hat\nu(\delta) \ge \nu(\delta, k) \land \mathrm{hum}(\delta)\bigr) \lor \sigma(\delta) = \text{除外}
```

## 許諾

全ての発行元の規格と資料で、$\pi(s) = \text{可}$ である。

| 発行元 | $\pi(s)$ | 根拠 |
|---|---|---|
| ISO（ISO/IEC/IEEE を含む） | 可 | 決定 1、2 |
| 国際電気標準会議（IEC）、電子回路の業界団体 IPC、日本産業規格（JIS）、米国機械学会（ASME） | 可 | 決定 3。2026-11-25 の時点の WAISO は、規則の文をエディターのコンテクストに置く（rules.censor_text） |
| 米国航空宇宙局（NASA）、米国食品医薬品局（FDA）、米国国立標準技術研究所（NIST）、CAD の変換の実装者の会（CAx-IF。CAx Implementor Forum）、工学解析の国際団体 NAFEMS、日本計算工学会 | 可 | 決定 18 |
| ISO 以外の全ての発行元 | 可 | 決定 37 |

規則の文をコンテクストに置く条件と $\ell_{\mathrm{LLM}}$ は、[generalization.md](../generalization.md)「コンテクストの組立て」の式による。新しく追加する規格が $\pi(s) \ne \text{可}$ なら、その規格は LLM で和訳しない。

## コンテクストの組立て

エディターとジャッジのコンテクストは、[generalization.md](../generalization.md) の $C_{\mathrm{editor}}(\delta)$ と $C_{\mathrm{judge}}(f)$ である。WAISO の段階の表は、次のように変わる。

| 段階 | 内容 |
|---|---|
| 0 原則 | $Q(\delta)$ のうち $\eta(q, \delta) = L$ の規則。$\pi = \text{可}$ なら文と $(s, c, \ell)$、それ以外は $(s, c, \ell_{\mathrm{LLM}})$ |
| 1 方針 | $T_d\vert_\delta$、$V$、$\mathcal{X}$、$\mathcal{Z}$、$\{\theta_q\}$ |
| 2 資料 | $\eta = P$ の所見の証拠、段落の単位の $\delta$ の箇所、上流の成果物 |
| 3 指示 | 作業の指示 |

censor_text は、成果物の型が分かるとき、$Q(\delta)$ の規則を返す。型は、[tree.md](tree.md)「成果物の型と、適用する規則」の方法で決定する。$Q_{\mathrm{aes}}$ の規則は、$\eta(q, \delta) = L$ のときだけ返す。ジャッジには、前の回の判定を見せない。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 記録なし | 最初の版。日付ごとの変更の記録はない |
| 2026-11-28 | 決定 55、57 に合わせ、レビューを通る条件に $x(\delta, k)$ を、$Q^{\varnothing}$ の形式に TPL の JSON を追加した。範囲、参照するドキュメント、変更の履歴の節を追加した |
| 2026-11-28 | 決定 69 に従い、$x(\delta, k)$ の呼び名を、ECSS の用語テーラリング（tailoring）を使用した「テーラリングの表の値」にした。レビューを通る条件の節で、ECSS-E-ST-40C Rev.1 の附属書 S.1 を引いてテーラリングを定義した。レビューの指摘に従い、threshold の値の説明と、MG の元の用語を記載した。FDA、IEC、IPC、JIS、ASME、GUI の元の用語を記載した。$\mathrm{maj}(q)$ を「値」と記載した。レビューを通る条件の、追加した項を箇条書にした |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 記録なし | 最初の版。日付ごとの変更の記録はない |
| 2026-11-28 | 決定 55、57 に合わせ、レビューを通る条件に除外の印 $x(\delta, k)$ を、$Q^{\varnothing}$ の形式に TPL の JSON を追加した。範囲、参照するドキュメント、変更の履歴の節を追加した |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 記録なし | 最初の版。日付ごとの変更の記録はない |
| 2026-11-28 | 決定 55、57 に合わせ、レビューを通る条件に除外の印 $x(\delta, k)$ を、$Q^{\varnothing}$ の形式に TPL の JSON を追加した。範囲、参照するドキュメント、変更の履歴の節を追加した |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 記録なし | 最初の版。日付ごとの変更の記録はない |
| 2026-11-28 | 決定 55、57 に合わせ、レビューを通る条件に除外の印 $x(\delta, k)$ を、$Q^{\varnothing}$ の形式に TPL の JSON を追加した。範囲、参照するドキュメント、変更の履歴の節を追加した |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 記録なし | 最初の版。日付ごとの変更の記録はない |
| 2026-11-28 | 決定 55、57 に合わせ、レビューを通る条件に除外の印 $x(\delta, k)$ を、$Q^{\varnothing}$ の形式に TPL の JSON を追加した。範囲、参照するドキュメント、変更の履歴の節を追加した |
