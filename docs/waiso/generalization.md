# WAISO の要件の一般化

このドキュメントは、WAISO の要件（[requirements.md](requirements.md)）を、規格の集合からハーネスを作成する一般の問題にまとめる。材料は [survey/](survey/README.md) の 5 本の調査である。電子回路の 20 本の規格は、この問題の入力の一つである。出典は「調査の名前「節の名前」」の形で示す。調査にない主張も断定の形で記載し、文の後に「（仮説）」を付ける。ユーザーに決定してもらう点は [questions.md](questions.md) にある。

## 一般化した問題

規格の集合 $\mathcal{S}$ を入力にして、ハーネス $H(\mathcal{S})$ を作成する。

```math
H(\mathcal{S}) = (T,\ Q,\ \Phi,\ \Delta,\ M), \qquad \mathcal{S} = \{ s_1, \dots, s_n \}
```

組の五つは次のとおりである。

- $T$：用語集
- $Q$：規則
- $\Phi$：工程
- $\Delta$：成果物
- $M$：規格同士の対応

規格の箇条ごとに、根拠の水準 $\ell$ を付与する（requirements.md「原文の入手」）。

### 記号

調査の間で同じ文字が別の意味を有するので、次のように付け替えた。表の 3 列目は、各調査で使用していた記号である。

| 記号 | 意味 | 調査での記号 |
|---|---|---|
| $x$、$X(s)$ | 規格 $s$ の文と、その集合 | requirement-extraction の $x$、$X(d)$ |
| $c(x)$ | 文 $x$ が属する箇条の番号 | このドキュメントで追加した |
| $e(x)$ | 文 $x$ が属する要素の種類（定義、箇条、注記など） | requirement-extraction の $e(x)$、translation-terms の $\epsilon(u)$ |
| $\kappa(x)$ | 文 $x$ の規定の種類（要求、推奨、許容など） | translation-terms の $\kappa(x)$、requirement-extraction の $\tau(x)$ |
| $\ell$ | 根拠の水準。$\text{知識} < \text{無料の範囲} < \text{本文}$ | translation-terms の $\lambda(t)$ |
| $T$、$t$ | 用語集と、その項目 | translation-terms の $T$、$t$ |
| $Q$、$q = (\psi_q, \theta_q)$ | 規則の集合と、検査の述語とパラメーターの組 | circuit-design の $q = (\varphi_q, \theta_q)$ |
| $\varphi(\delta)$ | 成果物 $\delta$ を最初に提出するレビュー | [docs/organize/formalization.md](../organize/formalization.md) のまま |
| $\kappa_{\mathrm{C}}$ | Cohen の $\kappa$。偶然の一致を除いた一致の度合いで、1 が完全な一致 | requirement-extraction、circuit-design の $\kappa$ |
| $\Phi$、$k$ | 工程の列と、工程を区切るレビュー | lifecycle-trace の $\Phi$、$k$ |
| $\Delta$、$\delta$ | 成果物（情報項目）の集合と、その要素 | lifecycle-trace の $\Delta$、$\delta$ |
| $\mu(\delta, k)$、$\mathcal{M}_\mu$ | レビュー $k$ で $\delta$ が達しているべき成熟度と、値の集合 | lifecycle-trace の $\mu$、$M$ |
| $L$ | 成果物の間のリンク | lifecycle-trace の $L$ |
| $M$、$m = (a, b, \gamma, \omega)$ | 規格同士の対応と、その 1 件 | standards-integration の $M$、$(a, b, \gamma, \tau)$ |
| $\sigma(\delta)$、$\tau(\delta)$ | 成果物の状態と、成果物がトレースするファイルの集合 | [docs/organize/formalization.md](../organize/formalization.md) のまま |

### 略語

| 略語 | 元の用語 |
|---|---|
| COGA | Making Content Usable for People with Cognitive and Learning Disabilities（W3C のガイド） |
| DRC、ERC | 設計規則の検査（design rule check）、電気的な規則の検査（electrical rules check） |
| DRD | Document Requirements Definition（ドキュメントの目次と内容の規定） |
| EARS | Easy Approach to Requirements Syntax（要求を五つの型で記載する規則） |
| ECSS、NASA | 欧州宇宙標準化協力機構、米国航空宇宙局 |
| IEV | 国際電気技術用語（IEC 60050） |
| KDP | Key Decision Point（次のフェーズに進めるかを決定する事象） |
| MOD | 対応国際規格を修正している JIS（Modified） |
| OSCAL | Open Security Controls Assessment Language（NIST の管理策と評価の言語） |
| RASE | Requirement、Applies、Select、Exception の印を規範の文に付ける方法 |
| F1 | 適合率と再現率の調和平均 |
| API、GUI、LLM | アプリケーションプログラミングインターフェース、グラフィカルユーザーインターフェース、大規模言語モデル |
| NIST | 米国国立標準技術研究所 |
| ISO、IEC、JIS | 国際標準化機構、国際電気標準会議、日本産業規格 |
| SysML | Systems Modeling Language（システムのモデルを記載する言語） |
| PROV-DM | W3C の来歴のデータモデル（PROV Data Model） |

### 規格の要素と、$T$ と $Q$ を取り出す元

ISO/IEC の規格では、規定の種類 $\kappa$ は動詞の形で決定される。要素の種類 $e$ ごとに、置ける規定の種類の集合 $A(e)$ も決定されている（requirement-extraction「規格の文の種類と要求の取り出し」、translation-terms「規格を訳す単位と一致の規則」）。$T$ は定義から、規則の元になる要求 $R(s)$ は要求の文から取り出す。

```math
\kappa(x) \in A(e(x)), \qquad
T(s) \leftarrow \{\, x \in X(s) : e(x) = \text{定義} \,\}, \qquad
R(s) = \{\, \rho(x) : x \in X(s),\ \kappa(x) = \text{要求} \,\}
```

$\rho(x)$ は、要求の文を EARS の型か意味役割の組で書き換えた形である（requirement-extraction「規格の文の種類と要求の取り出し」）。規格の要素のうち、まえがき、適用範囲、定義には、要求を記載しない規則がある。定義は無料の範囲にあるので、$T$ は本文を買わずに作成できる。要求の内容は本文にあり、本文を買うまで知識の水準にとどまる（requirement-extraction「要件との対応」）。

規則の水準は、箇条をどこまで参照したかで決定される（requirements.md「原文の入手」）。

```math
\ell(q) = \begin{cases}
\text{本文} & c(q) \text{ の本文を参照した} \\
\text{無料の範囲} & c(q) \text{ が目次か適用範囲にあり、本文は参照していない} \\
\text{知識} & \text{それ以外}
\end{cases}
```

用語集の項目は、COGA の和訳の 4 項目に 3 項目を追加した形である（translation-terms「COGA の和訳と比べて変える点」）。追加する 3 項目は、用語の種類（優先、許容、非推奨）、概念の番号、水準である。概念の番号は、IEV の番号か箇条の番号である。

```math
t = (\mathrm{en}(t),\ \mathrm{ja}(t),\ \mathrm{kind}(t),\ c(t),\ \mathrm{src}(t),\ \ell(t),\ \mathrm{note}(t))
```

### 規則の述語とパラメーター、判定の分担の方法

規則は、検査の述語 $\psi_q$ とパラメーター $\theta_q$ に分かれる。$d$ は仕様、$\mathit{env}$ は使用する環境である。

```math
q(x) = \psi_q(x;\ \theta_q), \qquad \theta_q = g_q(d,\ \mathit{env})
```

ERC と DRC の検査と、電子産業の業界団体 IPC の規格が規定する表と式は、$\theta_q$ を決定すればプログラムで判定できる。$\theta_q$ は、参照した範囲では人が決定している（circuit-design「規則の検査：プログラムと判断の境目」）。RASE の四つ組の target value は、$\theta_q$ に該当する（standards-integration「規則のコード：定義、選択、実装、評価の分離」）（仮説）。

$Q$ は、WASo-JP のルールと同じく四つに分類する。強いルール $Q_S$ に入る条件は、二つの調査がそれぞれ仮説として導いた。次の式は、その二つを合わせた仮説である。

```math
Q = Q_S \sqcup Q_{W'} \sqcup Q_N \sqcup Q_F, \qquad
q \in Q_S \iff \mathrm{dec}_q \text{ が一覧の照合、集合の比較、文法の検査で決まり、} \theta_q \text{ が理由と共に記録されている}
```

$\mathrm{dec}_q$ は、規則 $q$ の判定である。出典は、requirement-extraction「プログラムの判定と LLM の判定の分担の方法」と circuit-design「規則の検査：プログラムと判断の境目」である。文脈で決定される規則は、2 段で判定する。1 段目で、プログラムが一覧 $L_q$ との照合で候補を広く拾う。2 段目で、LLM が文脈を参照し、候補から違反を選択する（requirement-extraction「判定の分担の方法の式」）。

```math
C_q(x) = \{\, v \in x : v \in L_q \,\}, \qquad \hat V_q(x) = \{\, v \in C_q(x) : \mathrm{LLM}_q(v,\ \mathrm{ctx}_q) = \text{違反} \,\}
```

LLM の精度は、取り出しと判定とコードの生成で違う。

- 要求を含む条項を識別する F1：0.78〜0.82（requirement-extraction「要件との対応」）
- 要求の品質特性について、LLM の判定と人の判定の一致：$\kappa_{\mathrm{C}} = 0.05$〜$0.40$（同上）
- 規則の文から作成するテストのコードの合格率：24 % と 63.8 %（standards-integration「LLM で規則の文からテストのコードを作成する」）

### 工程、成果物、トレース

$\Delta$ の単位は、ISO/IEC/IEEE 15289（ライフサイクルの情報項目）の情報項目である。各 $\delta$ は、汎用の型 $g(\delta)$ と、対応する ISO/IEC/IEEE 15288（システムのライフサイクルプロセス）の工程を有する（lifecycle-trace「15288 の工程と 15289 の情報項目」）。NASA と ECSS は、成果物とレビューの対応を表で有する（lifecycle-trace「レビューで区切る工程のモデル」）。

```math
\mu(\delta, k) \in \mathcal{M}_\mu = \{\text{Initial},\ \dots,\ \text{Final},\ \bot\}, \qquad
\mathrm{req}(\delta, k) \in \{0, 1\}, \qquad
\varphi(\delta) = \min \{\, k : \mathrm{req}(\delta, k) = 1 \,\}
```

[docs/organize/formalization.md](../organize/formalization.md) の $\varphi(\delta)$ は、$\delta$ を最初に提出するレビューを表す。上の式の $\varphi(\delta)$ は、これと同じものである。$\hat\mu(\delta)$ は、$\delta$ が今達している成熟度である。レビュー $k$ は、必須の成果物の全てが、求める成熟度まで進んだときに通る（仮説）。

```math
\mathrm{pass}(k) \iff \forall \delta : \mathrm{req}(\delta, k) = 1 \Rightarrow \hat\mu(\delta) \ge \mu(\delta, k)
```

リンク $L \subseteq \Delta \times \Delta$ は、P-4 の $\tau(\delta)$ を与える（lifecycle-trace「要件との対応」）。P-4 は、承認の後にトレース先のファイルが変わった成果物を「要更新」にする規則である（[docs/organize/formalization.md](../organize/formalization.md)「成果物の状態」）。

```math
\tau(\delta) = \{\, p(\delta') : (\delta, \delta') \in L \,\}
```

適合率は出力したリンクのうち正しいリンクの割合、再現率は正しいリンクのうち出力できたリンクの割合である。LLM によるトレースリンクの復元は、CM1 のデータで、適合率 18 %、再現率 46 % であった。関係する理由と関係しない理由を先に記載させると、適合率 32.4 %、再現率 92.3 % になった。SysML v2 は、リンクを言語の構文で有し、復元が要らない（lifecycle-trace「LLM によるトレースリンクの復元と検査」）。成果物を作成するエージェントが、作成するときにリンクを記載する（仮説）。

指摘は、OSCAL と同じく、評価から規則の定義まで追えるようにする（standards-integration「規則のコード：定義、選択、実装、評価の分離」）。1 件の指摘に、規格、箇条、水準を付ける。

```math
\hat V_Q(\delta) = \{\, (q,\ s(q),\ c(q),\ \ell(q),\ \text{箇所}) : q \in Q,\ q \text{ が } \delta \text{ の箇所で偽} \,\}
```

### 規格同士の対応

1 件の対応は、概念の組、根拠、関係の型で記載する（standards-integration「規格の間の対応」）。

```math
m = (a,\ b,\ \gamma,\ \omega), \qquad
\gamma \in \{\text{syntactic},\ \text{semantic},\ \text{functional}\}, \qquad
\omega \in \{\text{subset of},\ \text{intersects with},\ \text{equal},\ \text{superset of},\ \text{no relationship}\}
```

NIST の 4 様式は、型と根拠を捨てると、型のない対応表に落ちる。IEC 81346 は結果の構造を、15288 は工程を受け持つ。二つを直接に結ぶ対応は、参照した範囲になかった（同上）。KiCad の参照指定の接頭辞と 81346-2 のクラスのコードは、別の体系である。用語集は、その対応を根拠と一緒に有する（circuit-design「参照指定と図記号の扱い」）。$a$ と $b$ には、規格の概念のほかに、ツールの概念も追加する（仮説）。MOD の JIS と、IEC の最新版との違いも、$M$ に 1 件ずつ記載する（translation-terms「電気技術の用語の日本語の訳語」）（仮説）。

### 根拠の水準を上げる作業

規格 $s$ の本文を買ったら、$s$ の規則を本文と照らし、水準を上げる（requirements.md「原文の入手」）。$Q(s)$ は $s$ を出典に有する規則、$q^{*}$ は本文と照らした後の規則、$\Delta(q)$ は $q$ で検査した成果物である。

```math
\mathrm{raise}(s) :\ \forall q \in Q(s),\ \ q := q^{*},\ \ \ell(q) := \text{本文}; \qquad
q \neq q^{*} \land \sigma(\delta) = \text{承認} \Rightarrow \sigma(\delta) := \text{要更新} \quad (\delta \in \Delta(q))
```

これは、規則のファイルを $\tau(\delta)$ に追加した P-4 である（仮説）。規格の版が上がったときも、同じ形で $Q$ を追従させる（仮説）。版の追従を扱った研究は見付かっていない（standards-integration「これから確認する点」）。要件では、WAISO が、水準を上げる作業を工程の一つとして管理する。そこで $\mathrm{raise}(s)$ を、状態 $\sigma$ を有する成果物として $\Delta$ に追加する（仮説）。

### コンテクストの組立て

エージェント $a$ が成果物 $\delta$ を $i$ 回目に作成する（$i - 1$ 回目の指摘を受けて修正する）とき、$a$ には次のものを連結して提供する。

```math
C_a = \mathrm{Concat}\bigl(Q(\delta),\ T|_{\delta},\ P|_{\delta},\ \{\, \delta' : (\delta, \delta') \in L \,\},\ \hat V^{(i-1)}_Q(\delta)\bigr), \qquad |C_a| \le L_{\max}
```

| 要素 | 内容 | 根拠 |
|---|---|---|
| $Q(\delta)$ | $\delta$ に適用する規則 | 検査のコードを記載するときは、API の資料を追加すると、pass@1（1 回の生成で正しいコードを出力する率）が 20 ポイントを超えて上がった（standards-integration「LLM で規則の文からテストのコードを作成する」） |
| $T\vert_{\delta}$ | $\delta$ に出る語の項目 | 文の単位（1〜2 項目）の正確さは 97 % 超、ドキュメントの単位（最大 1,000 項目）は 70〜80 %。二つの単位の比較では、分野と言語の組も違う（translation-terms「用語集を与えた LLM の翻訳」） |
| $P\vert_{\delta}$ | 必要な部品の情報 | 20 タスクの比較で、必要な部品の情報だけを提供すると合格率は 78.0 %、全部品の情報を提供すると 73.7 % であった。トークンは約 18,000 と約 35,000 であった（circuit-design「LLM による回路の設計」） |
| 上流の $\delta'$ | リンクでつながる情報項目 | 実行可能性の評点（4 が欠陥なし）は、会話で情報を引き渡す ChatDev で 2.25、ドキュメントと図で引き渡す MetaGPT で 3.75 であった（lifecycle-trace「成果物でつなぐエージェントの工程」） |
| $\hat V^{(i-1)}_Q(\delta)$ | 前の回の指摘。箇所の単位 | 誤りをピンの単位で返すと Pass@1 は 81.3 %、合否だけを返すと 57.7 % であった（circuit-design「LLM による回路の設計」） |

### 変数、目的、制約

決定する変数 $\Theta$ は次の八つである。

1. $T$ と $Q$ を取り出す手順：$e$ と $\kappa$ の判定、LLM と人の分担
2. 各 $q$ の種類（$S$、$W'$、$N$、$F$）と、$\theta_q$ の決定の方法
3. $\Phi$、$\Delta$、$\mu$、$\mathrm{req}$
4. $L$ の作成の方法：作成するときに記載するか、後で復元するか
5. $M$ の様式
6. 各エージェントの $C_a$
7. 人間が承認する箇所の集合 $H_{\mathrm{ap}}$
8. 水準 $\ell$：本文を買う規格の集合 $B \subseteq \mathcal{S}$ と、その順序

目的は、規格の本文から参照した規則の集合 $Q^{*}$ に対して、成果物に残る違反の期待値を小さくすることである。

```math
\min_{\Theta}\ \mathbb{E}_{\delta}\Bigl[\, \bigl| V_{Q^{*}}(\delta) \setminus \hat V_{Q}(\delta) \bigr| \,\Bigr]
```

この式は、[docs/society/generalization.md](../society/generalization.md) の目的の $V(m)$ を、$V_{Q^{*}}(\delta)$ に置き換えた形である。$\ell(q) < \text{本文}$ の規則は $q^{*}$ と違う場合があり、その違いは見逃しとして目的に入る。$B$ を広げると、目的の値（残る違反の期待値）は下がり、購入の費用は上がる。

| 制約 | 内容 | 出典 |
|---|---|---|
| 出典 | 全ての $q$ と $t$ が、規格、箇条、水準 $(s, c, \ell)$ を有する | requirements.md「原文の入手」 |
| 購入 | 今は $B = \emptyset$。今の段階では購入しない | requirements.md「原文の入手」 |
| 規定の種類 | $\kappa(x) \in A(e(x))$。訳文の文 $j(x)$ の規定の種類は、原文の文 $x$ と同じにする：$\kappa(j(x)) = \kappa(x)$。規定の種類と日本語の表現形式の対応表 $V$ は、用語集と同じく版を固定し、和訳の途中で変えない | translation-terms「規定の表現形式の対応」 |
| 構成の一致 | ユニットの ID を箇条番号にする | translation-terms「規格を訳す単位と一致の規則」 |
| 強いルール | $Q_S$ の判定は決定的で、$\theta_q$ を理由と共に記録する | requirement-extraction「判定の分担の方法の式」、circuit-design「プログラムと判断の境目の表」 |
| 規則の変更 | 人間が承認する | standards-integration「仕様駆動の開発のツール」 |
| 工程を実行する者 | 工程を実行するのは人間である | requirements.md「管理 GUI」 |
| 人間の注意 | $\lvert H_{\mathrm{ap}} \rvert \le B_h$ | lifecycle-trace「これから確認する点」 |
| コンテクストの長さ | $\lvert C_a \rvert \le L_{\max}$ | [docs/society/generalization.md](../society/generalization.md)「一般化した問題」 |

## 要件ごとの帰結

| 要件の節 | 帰結 | 調査と節 |
|---|---|---|
| 規格 | 20 本を $\mathcal{S}$ に追加し、要素の種類ごとに $T$ と $R$ を取り出す。IPC の 8 本は、ISO/IEC Directives の対象の外にある。IPC が要求に使用する動詞の形は、まだ確認していない | requirement-extraction「規格の文の種類と要求の取り出し」「これから確認する点」 |
| 設計書の要素と規格の対応 | 設計書の要素を情報項目 $\delta$ にし、型 $g(\delta)$ と 15288 の工程を付ける。81346 の参照指定は、部品を識別し、設計の結果の構造を表す | lifecycle-trace「15288 の工程と 15289 の情報項目」、standards-integration「規格の間の対応」 |
| 作業の順序 | 和訳のユニットは箇条番号で区切り、規定の種類を $V$ で保つ。統合では、規則を $Q_S$、$Q_{W'}$、$Q_N$、$Q_F$ に分類する | translation-terms「規格を訳す単位と一致の規則」、requirement-extraction「プログラムの判定と LLM の判定の分担の方法」 |
| 管理システムへのつなぎ方 | 成果物の表に $\mu$、$\mathrm{req}$、$L$ を追加する。指摘に $(s, c, \ell)$ を付け、規則のファイルを $\tau(\delta)$ に追加する（仮説） | lifecycle-trace「レビューで区切る工程のモデル」、standards-integration「OSCAL の層」 |
| 管理 GUI | コンテクストとエージェントの階層は、PROV-DM の delegation と、PROV-AGENT（PROV を LLM のエージェントに広げたモデル）で記録する。人間が承認する箇所の候補は、レビューの区切り（NASA の KDP）と、取り消せない操作である。どこにするかは、questions.md の質問 11 にした | lifecycle-trace「人間の承認と来歴の記録」 |
| 一般化 | $H(\mathcal{S}) = (T, Q, \Phi, \Delta, M)$。Spec Kit、Kiro、OSCAL、WASo-organize-harness は、どれも用語集を有しない。$T$ と $M$ は、それらに追加する要素である | standards-integration「仕様駆動の開発のツール」 |
| 原文の入手 | $T$ は無料の範囲の水準で作成できる。要求は知識の水準で、$\mathrm{raise}(s)$ で本文に上げる | requirement-extraction「要件との対応」、translation-terms「電気技術の用語の日本語の訳語」 |

## 調査結果どうしのトレードオフ

この節の内容は、[generalization-tradeoffs.md](generalization-tradeoffs.md) にある。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-30 | 語彙を分野の標準の用語に修正した。購入の扱いを、先送りの表現から今の段階の決定の文にした。この節を追加した |
| 2026-11-30 | 構造の規則 F-1 の字数の最大値を超えたので、節「調査結果どうしのトレードオフ」を [generalization-tradeoffs.md](generalization-tradeoffs.md) に分割した。語彙を分野の標準の用語に修正した |
