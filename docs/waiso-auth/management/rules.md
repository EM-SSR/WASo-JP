# MG の規則、既定の値、レビューの合格基準

## 範囲

このファイルは、プロファイル MG の次の事項を規定する。

- 規則の表に書く行
- 既定の値 $\Theta^{0}_{\text{MG}}$ と、成果物が書く値 $\Theta^{\varnothing}_{\text{MG}}$
- レビューの合格基準と、レビューの決定

検査の名前と式は [checks.md](checks.md) に、規格の水準は [formalization.md](formalization.md)「規格」にある。調査と決定のどちらにもない主張には、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [checks.md](checks.md) | 検査の名前と $\psi_q$ |
| [formalization.md](formalization.md) | 規格の水準、成果物の表、工程の列、略語 |
| [formalization/review.md](../formalization/review.md) | $Q^{\varnothing}$ の欄と式 |
| [出典の記録](../survey/evidence/management-standards-evidence.md) | 版、価格、出典の一文 |
| [management-standards](../survey/management-standards.md) | 材料の調査。split の式 |
| [decisions/docs-management-math.md](../decisions/docs-management-math.md) | 決定 57 |
| [decisions.md](../decisions.md) | 決定 42 |
| [design/formalization.md](../design/formalization.md) | 再実施するレビューの式 $\mathrm{redo}$ |

略語の元の用語は、[checks.md](checks.md) と [formalization.md](formalization.md) の略語の表と、formalization.md「略語」が挙げる表にある。CER、RMP、RAR、REVD は formalization.md「成果物の表」の記号で、PRG は「レビューに出さない成果物」の記号である。

## 規則

規則の版 1 のライターは、次の 41 個の行を規則の表に書く。水準は formalization.md「規格」と同じ 3 値である。版、価格、出典の一文は、[出典の記録](../survey/evidence/management-standards-evidence.md)にある。

| ID | 検査 | 規格と箇条 | 水準 | $\eta^{\circ}$ | しきい値と出典 |
|---|---|---|---|---|---|
| WR-1 | mg-acyclic | GAO-16-89G 附属書 IV | 本文 | P | なし |
| WR-2、3 | mg-logic | GAO-16-89G 最良の実践 2 | 本文 | P | 0：同じ箇条のチェックリスト |
| WR-4 | mg-critical-path | GAO-16-89G 附属書 VI 表 11 | 本文 | P | なし |
| WR-5、6、7 | mg-float | GAO-16-89G 最良の実践 7、附属書 VI | 本文 | P | $\Theta^{\varnothing}$：成果物が書く（決定 57） |
| WR-8 | mg-resource-load | GAO-16-89G 附属書 VI 表 11 | 本文 | P | $R_r$：計画が書く。タスクでは 20：Claude Code のドキュメント |
| WR-9 | mg-vertical-trace | GAO-16-89G 最良の実践 5 | 本文 | P | なし |
| WR-10 | mg-wbs-cover | 10C 附属書 C.2.1 | 本文 | P | なし |
| WR-11 | mg-evm | GAO-20-195G 表 23 | 本文 | P | 0.05：同 p. 258 |
| WR-12 | mg-evm | GAO-20-195G 表 23 | 本文 | P | 0.90、1.10：同 p. 258 |
| WR-13 | mg-evm | GAO-20-195G 表 23 | 本文 | P | $\Theta^{\varnothing}$：成果物が書く（決定 57） |
| WR-14 | mg-jcl | NPR 7120.5F 2.4.4.2〜2.4.4.4 | 本文 | P | 0.70、0.50：同。規模の条件を外す（決定 57） |
| WR-15 | mg-risk-index | 80C 図 5-5、5-6 | 本文 | P | E4、E5、D5：同（決定 57） |
| WR-16 | mg-split | 10C 附属書 H | 本文 | P | $\Theta^{\varnothing}$：WBS が $y^{+}$ と $y^{-}$ を書く（決定 57）。出典は「大半」と「約半々」 |
| WR-17 | mg-gate | 10-01C 5.6 | 本文 | P | なし |
| WR-18 | mg-gate | 24748-1 表 1 | 本文 | P | なし |
| WR-19 | なし | NPR 7120.5F 2.4.4.3 | 本文 | H | JCL が 0.70 を下回る理由を、人間が承認する |
| WR-20、21 | mg-items | 24748-1 5.1 | 本文 | P | 段階の計画と出口の条件、リスクと処置の版の記録 |
| WR-22 | なし | 24748-1 5.1 | 本文 | L | 技術的負債と、ほかの段階への影響の評価 |
| WR-23 | mg-items | 10C 附属書 A.2.1 | 本文 | P | PMP の 11 項目 |
| WR-24 | mg-items | 10C 附属書 C.2.1 | 本文 | P | WBS の項目 |
| WR-25 | mg-items | 10C 附属書 D.2.1 | 本文 | P | WPD の 18 項目 |
| WR-26、27 | mg-items | 60C 附属書 B.2.1、C.2.1 | 本文 | P | 日程の 8 項目、進捗の報告の 7 項目 |
| WR-28 | なし | 10C 附属書 D.2.1 | 本文 | L | WPD の目的、作業、出力が互いに合う |
| WR-29 | mg-items | 60C 5.2 | 本文 | P | マイルストーンの計画日の、報告日に対する傾き $\beta$ を記録から計算する。PRG が書く遅延と前倒しの別が、$\beta$ の符号に一致する |
| WR-30 | mg-items | 24748-4 6.3.1〜6.3.11 | 無料 | P | SEMP の 11 項目 |
| WR-31 | mg-items | 16326 7.2〜7.10 | 無料 | P | PMP の項目 |
| WR-32 | mg-items | 29148 附属書 B.2 | 無料 | P | ConOps の項目 |
| WR-33〜35 | mg-items | 60C 附属書 G、80C 附属書 B、C | 知識 | P | CER、RMP、RAR の項目 |
| WR-36 | なし | 55001 6.2.1 | 知識 | L | SAMP の内容 |
| WR-37 | なし | 55001 4.5 | 知識 | L | 全ての水準の決定をつなぐ |
| WR-38 | なし | 55001 10.3 | 知識 | L | 予測の処置 |
| WR-39、40 | なし | 21503、21504 | 知識 | L | ロードマップ、投資の配分 |
| WR-41 | なし | 56001 | 知識 | L | 段階ごとの仮説の検証 |

ID の範囲を 1 行に書いた行は、ID ごとに 1 行の規則になる。水準ごとの数は、本文が 29 個、無料が 3 個、知識が 9 個である。$\eta^{\circ}$ ごとの数は、P が 32 個、L が 8 個、H が 1 個である。$\mathcal{S}'_{\text{MG}}$ のほかの規格は、次のとおりである。これらの規則の行は、箇条を読んだ後に追加する。

- 書誌と要旨だけを読んだ規格：21500、21502、21505、21506、21508、21511、10006、31000、31010、56002、55000、55002、19770-1
- 版と発効の日付だけを読んだ規格：NPR 7123.1D

## 既定の値と、成果物が書くしきい値と、計算の値

```math
\Theta^{0}_{\text{MG}} = \bigl\{\, n_{\mathrm{pred}} = n_{\mathrm{succ}} = 0,\ \ \mathrm{TCPI} - \mathrm{CPI} \le 0.05,\ \ (\mathrm{SPI}^{-},\ \mathrm{SPI}^{+}) = (0.90,\ 1.10),\ \ \mathrm{JCL} \ge 0.70,\ \ \mathrm{JCL}_{\min} = 0.50,\ \ \mathcal{R}_{\mathrm{ng}} = \{\text{E4},\ \text{E5},\ \text{D5}\},\ \ R_{\mathrm{agents}} = 20 \,\bigr\}
```

SPI が $[\mathrm{SPI}^{-},\ \mathrm{SPI}^{+}]$ の外にある作業には、資源を移す処置を求める。$\mathcal{R}_{\mathrm{ng}}$ は、受け入れないリスクの指標である。

$\Theta^{\varnothing}_{\text{MG}}$ は、出典に値がなく、成果物が評価の前に書く値の集合である（決定 42、57）。$\Theta^{\varnothing}_{\text{MG}}$ は、規則のしきい値 $\Theta^{\varnothing}_{\theta}$ と、検査と手順が使う計算の値 $\Theta^{\varnothing}_{\mathrm{calc}}$ から成る。

```math
\Theta^{\varnothing}_{\text{MG}} = \Theta^{\varnothing}_{\theta} \cup \Theta^{\varnothing}_{\mathrm{calc}}, \qquad
\Theta^{\varnothing}_{\theta} = \{\, \theta_{\text{WR-5}}\ (\mathrm{TF}\ \text{の最大値}),\ \ \theta_{\text{WR-6}}\ (\text{制約の数}),\ \ \theta_{\text{WR-7}}\ (\text{ラグの数}),\ \ \theta_{\text{WR-13}}\ (\mathrm{CPI}\ \text{の最小値}) \,\}
```

```math
\Theta^{\varnothing}_{\mathrm{calc}} = \{\, \kappa,\ \ \mathrm{EAC}\ \text{の式},\ \ \mathrm{Dist},\ \ N,\ \ s_{\mathrm{JCL}},\ \ i_{\max},\ \ \lambda,\ \ y^{+},\ \ y^{-} \,\}
```

$\Theta^{0}_{\text{MG}}$ の値は、人間が承認した後に検査が使う（決定 57）。JCL の 0.70 とリスクの指標は、規模によらず全ての計画に適用される。

### 規則のしきい値

$\Theta^{\varnothing}_{\theta}$ の値は、review.md「成果物が書くしきい値」の欄に書く。日程のファイルについては、$\Theta^{\varnothing}_{\theta}$ のしきい値を PRG に書く。PRG は、日程のファイルを記録に挙げ、YAML のヘッダーにしきい値を書く（review.md「規則の表のパラメーターの列」）。TPL では、計画を書いたライターが、しきい値を JSON の thresholds に、review.md の YAML の欄と同じキーで書く。review.md の $Q^{\varnothing}$ の形式の条件は、TPL の JSON を含む。

### 成果物が書く計算の値

$\Theta^{\varnothing}_{\mathrm{calc}}$ の値は、成果物の YAML ヘッダーの欄 parameters に書く。TPL では、JSON の最上位のキー parameters に、同じキーで書く。各キーは、value（値）と written（書いた日付。YYYY-MM-DD）を持つ。

| キー | 記号 | 書く成果物 | 使う規則と手順 | 値の条件 |
|---|---|---|---|---|
| kappa | $\kappa$ | SEMP | WR-9（checks.md「計画」の不等式） | 0 より大きい数。単位は、金額をトークンで割った単位 |
| eac | EAC の式 | CMR、TPL | WR-11（TCPI） | ACWP、BAC、BCWP、CPI、SPI を変数に持つ式の文字列 |
| jcl_distribution | $\mathrm{Dist}$ | SEMP、CER、TPL | WR-14 | 三点の見積りを母数に持つ分布の名前。検査が計算できる分布から選択する |
| jcl_samples | $N$ | SEMP、CER、TPL | WR-14 | 1 以上の整数 |
| jcl_seed | $s_{\mathrm{JCL}}$ | SEMP、CER、TPL | WR-14 | 0 以上の整数 |
| replan_max | $i_{\max}$ | SEMP、TPL | checks.md「計画を修正する手順」 | 1 以上の整数 |
| launch | $\lambda$ | SEMP | formalization.md「工程の列」の $x(\delta, k)$ | 0 か 1 |
| split_yes、split_no | $y^{+}$、$y^{-}$ | WBS | WR-16 | 整数で、$0 \le y^{-} < y^{+} \le 11$ |

$y^{+}$ と $y^{-}$ は、$\mathrm{split}(w)$ で「はい」の数と比べる値である（[management-standards](../survey/management-standards.md)「ミクロの計画とマクロの計画を同じ式で扱う」の split の式）。質問は、10C の附属書 H にある 11 個である。附属書 H は、大半が「はい」なら分解し、大半が「いいえ」なら分解しないとする。附属書 H は「大半」の数を規定しないので、決定 57 により、WBS が $y^{+}$ と $y^{-}$ を書く。値の条件は、質問の数 11 と、二つの値の大小の順から決定される。$y^{-} < \sum_k y_k(w) < y^{+}$ のとき、$\mathrm{split}(w)$ は人間が判定する。

値を使う規則の判定の値は、次の式で決定される。$\mathrm{par}(q)$ は、規則 $q$ が使うキーの集合である。$t_{\mathrm{par}}(\delta, p)$ はキー $p$ の written の日付、$t_{\mathrm{eval}}(\delta)$ は review.md の評価の記録の最初の日付である。

```math
z_q(\delta) = \begin{cases}
\text{情報不足} & \exists p \in \mathrm{par}(q) :\ p \text{ の value か written がない} \lor p \text{ の値が値の条件を満たさない} \\
\text{違反} & \exists p \in \mathrm{par}(q) :\ t_{\mathrm{par}}(\delta, p) > t_{\mathrm{eval}}(\delta) \\
\text{検査の式による値} & \text{それ以外}
\end{cases}
```

対象外の成果物では、この式を使わない。検査は、$\kappa$ と $\lambda$ に、承認した SEMP の値を使う。同じ計画のほかの成果物の検査でも、この値を使う。

## レビューの合格基準と決定

MG のレビュー $k \in \Phi_{13}$ の合格基準は、review.md の $\mathrm{pass}_d(k)$ である。この式は、formalization.md「テーラリング」の、テーラリングの表の値 $x(\delta, k)$ を前提に持つ。テーラリングは、規格の要求を見直し、要求ごとにプロジェクトで適用するかどうかを表に書く手続である（ECSS-E-ST-40C Rev.1 の附属書 S.1）。WR-17 によって、重大な RID が全て閉じることも条件に入る（10-01C の 5.6）。レビューの決定は、24748-1 が表 1 で挙げる 5 個の選択肢から選択する。

```math
\mathrm{dec}(k) \in \{\text{次の段階を開始する},\ \text{この段階を続ける},\ \text{ほかの段階に移るか再実施する},\ \text{作業を停止して待つ},\ \text{完了する}\}
```

「ほかの段階に移るか再実施する」で段階 $p$ に戻るときは、$\phi(k') = p$ の最初のレビュー $k'$ から後を、全て再実施する。式は、[design/formalization.md](../design/formalization.md) の $\mathrm{redo}$ で、$\kappa_{\text{Design}}(p)$ を $k'$ に置き換えた式である（仮説）。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
| 2026-11-28 | 決定 57 に従い、出典のない計算の値（$\kappa$、EAC の式、JCL の分布と標本の数と乱数の種、$i_{\max}$、$\lambda$、$y^{+}$、$y^{-}$）を $\Theta^{0}_{\text{MG}}$ から外し、成果物が書く値 $\Theta^{\varnothing}_{\text{MG}}$ にした。規則の ID の接頭辞を、MG から WR に変えた |
| 2026-11-28 | 用語を、「合格基準」「最小値」「再実施」「接頭辞」の分野の標準の用語に修正した。決定 57 に従い、$y^{+}$ と $y^{-}$ の値の条件のうち、附属書 H の「大半」を基に導いた数の条件を除いた |
| 2026-11-28 | management-standards.md の用語に合わせて、「論理の欠落」「垂直のトレーサビリティー」「チェックリスト」に修正した |
| 2026-11-28 | 規則の表の検査の列の名前に、checks.md と同じ接頭辞 mg- を付けた。決定 69 に従い、$x(\delta, k)$ の呼び名を ECSS の用語テーラリング（tailoring）を使った「テーラリングの表の値」にし、テーラリングを定義した。節の名前を「既定の値と、成果物が書くしきい値と、計算の値」にした |
| 2026-11-30 | 決定の選択肢 dec(k) の 3 個の文字列を、強いルールの禁止の語を含まない形にした（src/WAISO-harness/waiso_for_management/checks/documents.py の DECISIONS） |
