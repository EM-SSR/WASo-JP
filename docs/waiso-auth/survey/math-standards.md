# waiso-for-math のプロファイルの調査：数式の表記、数値、証明の規格と、LLM の誤り

このトピックは、WAISO-Auth の要件のうち、次の四つの項目に関わる。

- **作成するもの**：依頼は、WAISO-Auth の下に WAISO-Math を作成することを求める。依頼の言葉は「数学の美しさは芸術だが、数学そのものを芸術にしてはいけない」である。
- **規格**：分野 Math の規格は、依頼の表にない。この調査は、規格の候補を挙げる。使用する規格はユーザーが決定する。
- **作業の順序 1**：規格の無料の範囲を和訳する。この調査は、その範囲を確認する。
- **一般化**：分野 Math のプロファイル $\Pi_{\text{Math}}$ は、ほかの分野のプロファイルと同じ形を有する（[formalization/tree.md](../formalization/tree.md)）。

出典の記録は [math-standards-evidence.md](evidence/math-standards-evidence.md) にある。重なる WAISO の調査はない。WAISO-Auth の調査で重なるものは、節「参照するドキュメント」にある。ISO と IEC の版、価格、状態は、全て 2026-11-28 に ISO の規格のページで確認した。

結論を先に記載する。数学の成果物の各要素には、次の規格がある。

- 数式の記号：ISO 80000-2
- 浮動小数点の計算：ISO/IEC 60559
- 不確かさ：GUM
- 形式仕様：Z 記法

証明は、証明支援系で検証する。正しさの判定は、検証器と人に置く。美しさは、正しさと別の次元として評定する。

## 略語

このドキュメントで使用する略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| GUM、VIM | 測定の不確かさの表現のガイド、国際計量基本用語集 |
| JCGM、BIPM | 計量のガイドの合同委員会、国際度量衡局 |
| NIST | National Institute of Standards and Technology（米国国立標準技術研究所） |
| DLMF | NIST の Digital Library of Mathematical Functions |
| AMS | American Mathematical Society（米国数学会） |
| VDM、EBNF | Vienna Development Method、拡張バッカス・ナウア記法 |
| PRM | Process Reward Model。解の各ステップの正しさを採点するモデル |
| F1 | 二つの正解率の調和平均。ProcessBench では、誤りのある解と正しい解での正解率を使用する |
| Math、SW | WAISO-Auth の分野。Math は waiso-for-math、SW（Software）は waiso-for-software の分野である |
| $E_\Pi$ | プロファイルの依存の辺の集合（[profiles/generalization.md](../profiles/generalization.md)） |
| CHF | スイスフラン。ISO と IEC の規格の価格の単位 |
| JSA、JISC | 日本規格協会、日本産業標準調査会 |
| OBP | Online Browsing Platform。ISO の規格の一部を無料で試し読みできる Web サイト |
| USAMO | USA Mathematical Olympiad（米国数学オリンピック） |
| SRR、PDR、CDR、QR、AR、ORR | ECSS の 6 回のレビュー（システム要求、基本設計、詳細設計、認定、受入れ、運用準備） |

ほかの略語（ISO、IEC、JIS、W3C、LLM（大規模言語モデル）、ECSS など）は [method.md](method.md) の略語の表にある。

## 範囲

このドキュメントは、分野 Math の規格の候補と、プロファイルの要素の候補を挙げる。対象は、次の規格と研究である。

- 数式の表記、数値、統計、不確かさの規格
- 形式仕様と証明の規格とツール
- LLM の誤りの研究

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [.work/waiso-auth/request-docs-mgmt-math.md](../../../.work/waiso-auth/request-docs-mgmt-math.md) | WAISO-Math を求める依頼 |
| [method.md](method.md) | 調査の指示 |
| [math-standards-evidence.md](evidence/math-standards-evidence.md) | 出典の記録 |
| [formalization/tree.md](../formalization/tree.md) | プロファイルの組 $\Pi_d$ |
| [generalization.md](../generalization.md) | 判定者の分類の方法 $\eta$ |
| [profiles/generalization.md](../profiles/generalization.md) | プロファイルの依存の辺 $E_\Pi$ |
| [decisions.md](../decisions.md) | ユーザーの決定（決定 41） |
| [software-languages.md](software-languages.md) | Lean の証明の検査（重なる調査） |
| [software-standards.md](software-standards.md) | 工程の列と、LLM のレビューの精度（重なる調査） |
| [compliance-checking.md](compliance-checking.md) | 判定者の分類の方法（重なる調査） |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
| 2026-11-30 | 構造の規則 F-1 の字数の最大値を超えたので、節「これから確認する点」を [math-standards-open-points.md](math-standards-open-points.md) に分割した。語彙を分野の標準の用語に修正した |

## 一般化した問題と結論

waiso-for-math は、次の組を出力する。

```math
\Pi_{\text{Math}} = (\text{Math},\ \mathrm{Fmt}_{\text{Math}},\ Y_{\text{Math}},\ K'_{\text{Math}},\ \Phi_{\text{Math}},\ \Delta_{\text{Math}},\ \Theta^{0}_{\text{Math}})
```

結論は次の五つである。

1. **規格**：数式の記号は ISO 80000-2:2019 が規定する。ISO と IEC の規格を記載するときの指針 Directives Part 2 は、数式の記号に ISO 80000-2 を使用することを求める。全文が CHF 0 の ISO の規格は 6 本ある。
2. **プログラムで判定する量**：次の量は、ドキュメントと記録から計算できる。
   - 未定義の記号の数
   - 二つの意味を有する記号の数
   - 不確かさの有効数字の桁数
   - 数値の再計算の差
   - 証明が使用する公理
3. **美しさと正しさ**：数学者 255 人の評定では、美しさ（aesthetics）と厳密さ（precision）は別の因子に分かれた。
4. **LLM の誤り**：LLM の証明の得点は、USAMO 2025 で最高 30 % であった。LLM の採点者は、得点を人の採点の最大 22 倍にした。
5. **検証器**：ある形式化のシステムでは、Lean の検証に通った出力は 87.2 % で、意図と一致した出力は 57.7 % であった。証明の検証は、定理の文が意図どおりであることを示さない。

## 規格の一覧

数式の記号の ISO 規格は ISO 80000-2 で、ほかの群にも ISO 規格がある。表の価格の単位は CHF である。状態の語は、ISO の段階の番号に次のように対応する。

- 改訂：90.92
- 確認：90.93
- 見直し：90.60
- 発行：60.60

| 群 | 規格 | 版、ページ | 状態 | 価格 |
|---|---|---|---|---|
| 量と記号 | ISO 80000-1 | 第 2 版 2022-12、22 | 発行 | 135 |
| 量と記号 | ISO 80000-2 | 第 2 版 2019-08、36 | 改訂。次の版は準備の段階 | 181 |
| 量と記号 | IEC 80000-13 | 第 2 版 2025-02、40 | 発行 | 115 |
| 数値 | ISO/IEC 60559 | 第 1 版 2020-05、74 | 発行 | 204 |
| 数値 | IEEE 754 | 2019 | 有効 | 表示なし |
| 数値 | ISO/IEC 10967-1、-2、-3 | 2012、2001、2006 | 確認 | 0 |
| 統計 | ISO 3534-1〜-4 | 2006〜2014 | 改訂、見直し、確認 | 159〜227 |
| 統計 | ISO 5725-1〜-6 | 1994〜2025 | 発行、確認、改訂 | 135〜225 |
| 統計 | ISO 16269-4、-6、-7、-8 | 2001〜2014 | 見直し、確認 | 67〜227 |
| 不確かさ | ISO/IEC Guide 98-1、-3、-4、-6（GUM） | 2008〜2024 | 発行、確認 | 100〜227 |
| 不確かさ | JCGM 100:2008 と追補 1（2026） | なし | BIPM が公開 | 無料 |
| 用語 | ISO/IEC Guide 99（VIM） | 第 1 版 2007-12、92 | 改訂。次の版の案（DGuide 99）は照会の投票を完了した段階（40.60） | 227 |
| 用語 | JCGM 200:2012 | なし | BIPM が公開 | 無料 |
| 数式の形式 | ISO/IEC 40314（MathML 3.0） | 2016-02、403 | 確認 | 0 |
| 数式の形式 | W3C の MathML 3.0 第 2 版 | 2014-04-10 | 勧告。MathML 4 は 2026-11-21 の草案 | 無料 |
| 数式の形式 | OpenMath 2.0 Revision 2 | 2019 | 規範の版 | 無料 |
| 形式仕様 | ISO/IEC 13568（Z 記法） | 2002-07、189 | 確認 | 0 |
| 形式仕様 | ISO/IEC 13817-1（VDM） | 1996-12、399 | 確認 | 227 |
| 形式仕様 | ISO/IEC 14977（EBNF） | 1996-12、12 | 確認 | 0 |
| 書き方の指針 | NIST DLMF | 1.2.8、2026-09-15 | 公開 | 無料 |

価格の条件は、次の 3 種類に分かれる。

| 条件 | 規格 |
|---|---|
| 本文が無料（購入の手続なし） | JCGM 100、JCGM 200、W3C の MathML、OpenMath、DLMF |
| 価格が 0 で、ISO の販売サイトで購入の手続が必要 | ISO/IEC 10967-1、10967-2、10967-3、13568、14977、40314 |
| 有料 | 表のほかの規格 |

GUM の本文は BIPM が無料で公開する。ただし、複製と翻訳には BIPM の所長の書面の許可が必要である。

対応する JIS は 2 本を確認した。JIS Z 8000-2:2022 は ISO 80000-2:2019 に一致する（IDT）。JIS Z 8000-1:2014 は ISO 80000-1:2009 を変更した規格（MOD）で、ISO の一つ前の版に対応する。JIS Z 8000 群は第 1 部〜第 12 部で、IEC 80000-13 に対応する部はない。JSA の Web サイトは途中で接続を拒否した。そのため、JIS の価格は確認していない。統計と GUM に対応する JIS も確認していない。

まとめると、数式の表記の ISO 規格は ISO 80000-2 である。ほかの群にも、表のとおり ISO 規格がある。本文が無料の規格は 5 件で、CHF 0 の ISO の規格は 6 本である。

出典は次のとおりである。

- 本文を参照したもの：JCGM 100:2008（2 ページ、5.1.2、7.2.6）
- 本文の一部を参照したもの：JIS Z 8000-1 と JIS Z 8000-2 の試し読み（まえがき、序文、箇条 1）
- 書誌と要旨を参照したもの（リンクは出典の記録にある）：
  - ISO の規格ページ 30 件と、ISO の公開データ
  - IEEE 754 のページ、W3C の MathML の 3 件、OpenMath
  - DLMF、BIPM の一覧

## 数式の書き方の規則

ISO/IEC Directives Part 2 は、数式の記号の規則を規定する。その 2021 年版の 27.5 と 9.3 は、数式に次の規則を置く。

- 数式は数学的に正しい形で記載する。
- 記号の意味は、数式と一緒に説明するか、記号と略語の箇条に記載する。
- 量とその数値に、同じ記号を使用しない。
- 変数は、斜体の 1 文字の記号で記載する。
- 数式の記号は ISO 80000-2 に従う。
- 値には単位を示す。

Directives の附属書の表は、正接を tan で記載するとする。底が 10、e、2、a の対数は、それぞれ lg、ln、lb、$\log_a$ で記載する。

ISO 80000-2 の表の目的は、各概念を識別することである（JIS Z 8000-2 の 0.1）。記号の完全な定義は、ドキュメントの側で記載する（仮説）。Knuth らの Mathematical Writing（1987 年の講義）は、§1 で次の規則を挙げる。

- 異なる数式の記号の間に語を置く。
- 文の先頭に記号を置かない。
- 文の中では、⇒、∀、∃ を語で記載する。
- 二つのものに同じ記法を使用しない。

Halmos は、記述を開始する前に記法を設計することを勧める。DLMF は、各章の最初の節で記法を規定し、全ての記法の索引を有する。

記号を次のように置く。

- $S(\delta)$：ドキュメント $\delta$ の数式に現れる記号の集合
- $D(\delta)$：定義した記号の集合
- $m(s)$：記号 $s$ の意味の集合

Directives 27.5 にある記号の説明の規則と、Knuth らが挙げる記法の重複の規則は、次の数で判定できる（仮説）。

```math
n_{\mathrm{undef}}(\delta) = \lvert S(\delta) \setminus D(\delta) \rvert, \qquad
n_{\mathrm{dup}}(\delta) = \lvert \{\, s \in D(\delta) : \lvert m(s) \rvert > 1 \,\} \rvert
```

まとめると、ISO の指針で、次の規則が決定される。

- 記号の定義
- 記号の重複
- ISO 80000-2 の記号
- 単位の表示

文と記号の配置の方法は、Knuth らの規則で決定される。

出典は次のとおりである。

- 本文を参照したもの：ISO/IEC Directives Part 2:2021（9.3、27.5）
- 本文の一部を参照したもの：Knuth らの Mathematical Writing（§1）、Halmos の How to Write Mathematics（5 節の抜粋）、DLMF の序論
- 参照していないもの：AMS の書式の指針（ボットの検査で取得できなかった。）

## プログラムで判定できる量とツール

次の表の量は、全てプログラムで数えられる。ただし、数値の再計算の許容幅には、出典のしきい値がない。

| 量 | 式 | しきい値の候補と出典 | ツール（ライセンス） |
|---|---|---|---|
| 未定義の記号 | $n_{\mathrm{undef}}$ | 0（Directives 27.5） | LaTeXML 0.8.8 で MathML にして記号を計数する |
| 二つの意味の記号 | $n_{\mathrm{dup}}$ | 0（Directives 27.5、Knuth §1） | 同上 |
| 不確かさの桁 | 有効数字の桁数 | 2 以下（GUM 7.2.6） | 正規表現 |
| 合成標準不確かさ | GUM の式 (10) | 再計算の値と一致 | SymPy 1.14.0（BSD）、Pint 0.26.2（BSD-3-Clause） |
| 数値の再計算 | $\lvert v - \hat v \rvert \le \epsilon_q$ | $\epsilon_q$ の出典なし | mpmath 1.4.1（BSD-3-Clause） |
| 浮動小数点の適合 | 結果の差の数 | 0 | TestFloat 3e（Berkeley の open-source license） |
| 証明の公理 | $\mathrm{Ax}(t) \subseteq A_{\mathrm{perm}}$ | 未完の証明が 0 | Lean 4.36.0 の `#print axioms`、Rocq 9.3.0 の Print Assumptions |

$v$ はドキュメントが記載した値、$\hat v$ は再計算した値である。GUM の式 (10) は、相関のない入力の合成標準不確かさを、次のように規定する。

```math
u_c^2(y) = \sum_{i=1}^{N} \left( \frac{\partial f}{\partial x_i} \right)^2 u^2(x_i)
```

GUM の 7.2.6 は、$u_c(y)$ と拡張不確かさ $U$ を、通常は有効数字 2 桁までで示すとする。推定値 $y$ は、不確かさに合わせて丸める。

証明の検査では、定理 $t$ が依存する公理の集合 $\mathrm{Ax}(t)$ を、許可した公理の集合 $A_{\mathrm{perm}}$ と比べる。Lean の `#print axioms` と `lake check` は [software-languages.md](software-languages.md) にある。Rocq の Print Assumptions は、定理が依存する次のものを全て示す。

- 公理
- パラメーター
- 変数

Isabelle は Isabelle2026（2026 年 10 月）が最新版である。Isabelle で未完の証明を検出する方法は、確認していない。

まとめると、次の量は、プログラムで数えられる。

- 記号の定義と重複
- 不確かさの桁
- 数値の再計算の差
- 証明の公理

再計算の差の許容幅 $\epsilon_q$ には、出典のしきい値がない。

出典は次のとおりである。

- 本文を参照したもの：JCGM 100:2008（5.1.2、7.2.6）
- 本文の一部を参照したもの：Rocq の参照マニュアル 9.1.0（Print Assumptions）、TestFloat と LaTeXML の公式ページ
- 書誌と要旨を参照したもの：PyPI と GitHub のリリース

## 正しさと美しさを区別する

数学者の評定では、美しさと厳密さは別の因子に分かれる。Inglis・Aberdein（2015）は、数学者 255 人に、証明を表す 80 個の形容詞を評定させた。著者らは、探索的因子分析（多数の評定の相関から、少数の共通の因子を推定する統計の方法）で、5 因子を抽出した。5 因子は、分散の 44.7 % を説明した。因子の間の相関は、全て $R^2 < .1$ であった。そのため、著者らは直交する回転を使用した。解釈した 4 因子は次のとおりである。

| 因子 | 因子負荷が大きい形容詞 |
|---|---|
| aesthetics | striking、ingenious、deep、beautiful、elegant |
| intricacy | dense、difficult、intricate。simple は負 |
| utility | practical、informative、useful |
| precision | careful、precise、meticulous、rigorous |

beautiful と simple の順位相関は $r_s = .078$（$p = .217$）であった。elegant と simple は $r_s = .148$ であった。

この結果から、正しさの規則の集合 $Q_{\mathrm{corr}}$ と美しさの規則の集合 $Q_{\mathrm{aes}}$ を区別する（仮説）。提出の判定は $Q_{\mathrm{corr}}$ だけで決定する。$Q_{\mathrm{aes}}$ の評定は所見として記録し、提出の判定に使用しない。

```math
\mathrm{submit}_{\text{Math}}(\delta) \iff \forall q \in Q_{\mathrm{corr}} :\ z_q(\delta) \in \{\text{合格},\ \text{対象外}\}, \qquad
Q_{\mathrm{aes}} \cap Q_{\mathrm{corr}} = \emptyset
```

決定 41（[decisions.md](../decisions.md)）は、Design の美しさの規則を、途中の成果物ではサブエージェントが、最終成果物では人間が判定するとした。$Q_{\mathrm{aes}}$ の判定者も、同じ形にできる（仮説）。判定者 $\eta(q)$ は、プログラム $P$、LLM $L$、人 $H$ のどれかである（[generalization.md](../generalization.md)）。$Q_{\mathrm{corr}}$ のうち、形式の証明は $\eta = P$、自然言語の証明は $\eta = H$ に置く（仮説）。根拠は、次の節の採点者の偏りである。

まとめると、数学者の評定では、美しさと厳密さは別の次元である。美しさの評定は、厳密さの評定と独立に扱える。

出典は次のとおりである。

- 本文を参照したもの：Inglis・Aberdein 2015（4〜5 節）

## LLM の証明と計算の誤り

検証器を組み合わせると、LLM の証明と計算の正解率は上がる。ただし、形式の検査は、定理の文の正しさを決定しない。

| 研究 | 設定 | 結果 |
|---|---|---|
| Petrov ら 2025 | USAMO 2025 の 6 問の証明を専門家が採点 | 最高は DeepSeek-R1（05/28）の 12.6 / 42。LLM の採点者は得点を最大 22 倍にした |
| ProcessBench（Zheng ら 2025） | 3,400 件の解で、最初の誤りのステップを特定する | 最終の答えが正しく過程が誤りの割合：GSM8K 3.5 %、MATH 18.8 %、OlympiadBench 32.2 %、Omni-MATH 51.8 %。F1：o1-mini 87.9、GPT-4o 61.9 |
| Lightman ら 2023 | ステップごとの人の採点 80 万件で PRM を学習 | MATH の試験の問題から代表として選択した集合で、78 % を解いた |
| PAL（Gao ら 2023） | 計算を Python のインタープリターに任せる | GSM8K で、思考の連鎖の PaLM-540B を 15 ポイント上回った |
| DeepSeek-Prover-V2（2025） | Lean で検査する証明の生成 | miniF2F-test 88.9 %、PutnamBench 658 問のうち 49 問 |
| Wu ら 2022 | 競技の問題を Isabelle/HOL に形式化 | 25.3 % が完全に正しかった |
| Poiroux ら 2025 | 定理の文の形式化 | 学部の水準で最高 45.1 % |
| Zhang ら 2026 | 大学の水準の 227 件、8 システム | コンパイル 87.2 %、意図と一致 57.7 %。差は 1.3〜29.5 ポイント |

Petrov らは、最初の誤りを次の 4 種類に分類した。最も多いのは論理の誤りであった。

- 論理：論理の誤りか、根拠のない飛躍
- 仮定：証明していない仮定か、誤った仮定
- 着想：解き方の方針の誤り
- 代数と計算：計算の誤り

検証器と組み合わせた構成は、次の二つに分かれる（仮説）。

- 計算：インタープリターか数値のライブラリーが答えを出力する。LLM は式を記載する。
- 証明：証明支援系の検査が合否を決定する。定理の文は人が承認する。

```math
\mathrm{accept}(t) \iff \mathrm{check}(t) \land \mathrm{Ax}(t) \subseteq A_{\mathrm{perm}} \land \mathrm{stmt}(t) = \mathrm{stmt}^{*}
```

$\mathrm{stmt}^{*}$ は、人が承認した定理の文である。Zhang らの結果で差が最大のシステムでは、$\mathrm{check}(t)$ を満たした形式化の約 34 %（$(87.2 - 57.7) / 87.2$）が、意図と一致しなかった。

まとめると、最終の答えの一致は、過程の正しさを示さない。LLM は、自然言語の証明の採点者として得点を高く付けた。形式の検査は証明の正しさを決定するが、定理の文の正しさは決定しない。

出典は次のとおりである。

- 本文の一部を参照したもの：Petrov ら 2025（HTML 版の結果と失敗の分析）、ProcessBench（3 節、表 3）
- 要旨を参照したもの：Lightman ら 2023、PAL、DeepSeek-Prover-V2、Wu ら 2022、Poiroux ら 2025、Zhang ら 2026

## プロファイルの要素への対応

ここまでの節の結果から、要素の候補を次のように置く（仮説）。

| 要素 | 候補 | 根拠 |
|---|---|---|
| $\mathrm{Fmt}_{\text{Math}}$ | 数式を含む qmd、MathML、.lean、.v、.thy、数値の記録（JSON） | MathML、LaTeXML、証明支援系 |
| $Y_{\text{Math}}$ | 定式化のドキュメント、記号表、形式の証明、数値計算の記録、不確かさの評価 | Directives 27.5、GUM |
| $K'_{\text{Math}}$ | $n_{\mathrm{undef}}$、$n_{\mathrm{dup}}$、80000-2 の記号、単位の表示、不確かさの桁、数値の再計算、証明の公理、定理の文の照合 | 節「プログラムで判定できる量とツール」 |
| $\Phi_{\text{Math}}$ | SRR、PDR、CDR、QR、AR、ORR | ほかの分野と同じ列。数学に固有の工程の出典はない |
| $\Delta_{\text{Math}}$ | $Y_{\text{Math}}$ の型の成果物 | なし |
| $\Theta^{0}_{\text{Math}}$ | $n_{\mathrm{undef}} = n_{\mathrm{dup}} = 0$、不確かさの有効数字 2 桁以下、未完の証明 0 | Directives 27.5、GUM 7.2.6 |
| $\Theta^{\varnothing}_{\text{Math}}$ | 数値の再計算の許容幅 $\epsilon_q$ | 出典なし |

waiso-for-software は、Lean の証明の検査 $K'_{\text{SW}}(\text{Lean}, \text{proof})$ を既に有する（[software-languages.md](software-languages.md)）。判定の関数 $\nu_{\text{proof}}$ は、未完の証明と許可にない公理を所見にする。Math は、この関数をそのまま使用できる。Math が追加するのは、次の二つである（仮説）。

- 定理の文の照合 $\mathrm{stmt}(t) = \mathrm{stmt}^{*}$。`lake comparator` の `theorem_names` が使用できる。
- Rocq と Isabelle の呼出しと変換

Math が SW の検査を使用するには、$E_\Pi$ に $(\text{Math},\ \text{SW})$ を追加する（仮説）。この依存を追加するかは、ユーザーが決定する。

## 要件との対応

| 要件の項目 | 一般化した問題 | その問題を扱った研究の結果 |
|---|---|---|
| 作成するもの（WAISO-Math） | 分野 Math の成果物の型と検査を決定する | ISO 80000-2、Directives 27.5、GUM、証明支援系で、記号、数値、証明を検査できる |
| 作成するもの（美しさと芸術） | 美しさと正しさの判定を分離する | 美しさ（aesthetics）と厳密さ（precision）は、別の因子に分かれた |
| 規格 | 分野 Math の $\mathcal{S}'_d$ を選択する | 表記は ISO 80000-2。本文が無料の規格は 5 件で、CHF 0 の ISO の規格は 6 本である |
| 作業の順序 1（無料の範囲の和訳） | 和訳できる本文を選択する | GUM の翻訳には BIPM の許可が必要である |
| 一般化（判定者の分類の方法） | LLM に任せる範囲を決定する | LLM の採点者は得点を最大 22 倍にした。コンパイルと意図の一致の差は最大 29.5 ポイント |

## これから確認する点

この節の内容は、[math-standards-open-points.md](math-standards-open-points.md) にある。

