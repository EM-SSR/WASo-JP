# エディターとジャッジのカナリアの定式化

## 範囲

このドキュメントは、スキル WASo-JP harness のカナリアを式で規定する。カナリアは、判定の対象に追加する偽の違反と偽の反論である。エディターとジャッジが対象を注意して参照したかを、カナリアへの判定で決定する。実装は src/WASo-JP-harness/society/canary.py と society/censor.py にある。カナリアへの気付きの統計は、[stats.md](stats.md) にある。

カナリアのソースは 2 種類ある。ルールベースのカナリアは、data/ のファイルにある。生成的カナリアは、エディターのサブエージェントが作成し、表 canaries に格納される。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization.md](formalization.md) | 検閲の回、エディターに提供するコンテクスト、ドキュメントのレビュー |
| [decisions.md](decisions.md) | 決定 8（違反を埋め込んだ文章） |
| [state-machine.md](state-machine.md) | job と反論の状態、記録の表、管理システムの API |
| [stats.md](stats.md) | 状態のデータベースの統計のビューと、管理 GUI の統計のビュー |

## 記号

| 記号 | 意味 |
|---|---|
| $C = \{W', N, F\}$ | エディターの種類。formalization.md の $c$ である |
| $J$ | ジャッジのカナリアの担当を表す値。表 canaries の列 censor に記載する |
| $j$ | エディターの job 1 件。$k(j)$ は回、$c(j)$ は種類、$r(j)$ は再実行の番号である |
| $x$ | カナリアを追加する前の対象の文章。メッセージの本文か、レビューで最初に列挙したファイルの本文である |
| $\mathrm{par}(y)$、$n(y)$ | 文章 $y$ を空行で区切った段落の列と、その長さ |
| $B_c^{\mathrm{rule}}$ | 種類 $c$ のルールベースのカナリアの集合。data/planted.jsonl の、censor が $c$ の行である |
| $R_J^{\mathrm{rule}}$ | ジャッジのルールベースのカナリアの理由の集合。data/judge-canaries.tsv の列 reason である |
| $G_{c}^{\sigma}$ | 表 canaries の、担当が $c \in C \cup \{J\}$ で状態が $\sigma$ の行の集合。$\sigma \in \{\text{trial}, \text{active}, \text{rejected}\}$ は、試行中、使用できる、不採用である |
| $h(g)$、$\mu(g)$ | 生成的カナリア $g$ が気付かれた回数（hits）と、見逃された回数（misses） |
| $\mathrm{text}(p)$、$\mathrm{quote}(p)$ | カナリア $p$ の段落と、段落の中の違反の箇所 |
| $\mathcal{Q}(j)$、$q(f)$ | $j$ のエディターが waso_verdict で返した指摘の集合と、指摘 $f$ の引用 |
| $a \sqsubseteq b$ | $a$ が $b$ の部分文字列であること |
| $\mathrm{Unif}(X)$ | 有限集合 $X$ の一様分布 |
| $\rho$ | 本物の反論 1 件。表 rebuttals の、列 canary_of が空の行である |

定数は、society/canary.py と society/censor.py にある。

| 名前 | 値 | 意味 |
|---|---|---|
| ROUNDS | 4 | 検閲の回の数の最大値 |
| RETRIES | 2 | 見逃した job か、判定を採らなかった反論に、新しいエディターかジャッジを起動する回数の最大値 |
| POOL | 12 | 使用できる状態と試行中の生成的カナリアを、担当ごとにこの数まで保つ |
| PROMOTE | 2 | 試行中のカナリアを使用できる状態にする、気付かれた回数 |
| DROP | 2 | 試行中のエディターのカナリアを不採用にする、見逃された回数 |
| GENERATE | 5 | カナリアを作成する job 1 個に作らせるカナリアの数 |

## エディターのカナリア

### 主のカナリアと試行中のカナリア

job $j$ ごとに、主のカナリア $p$ を 1 個選択する（`canary.pick_editor`）。$c = c(j)$ とする。主のカナリアの集合 $B_c$ は、ルールベースのカナリアと、使用できる状態の生成的カナリアの和である。

```math
B_c = B_c^{\mathrm{rule}} \cup G_c^{\mathrm{active}}, \qquad p \sim \mathrm{Unif}(B_c), \qquad \mathrm{at}(p) \sim \mathrm{Unif}\{1, \dots, \max(n(x), 1)\}
```

$B_c = \emptyset$ の job には、カナリアを追加しない。$G_c^{\mathrm{trial}} \neq \emptyset$ のときは、試行中のカナリア $p'$ も 1 個選択する。

```math
p' \sim \mathrm{Unif}(G_c^{\mathrm{trial}}), \qquad \mathrm{at}(p') \sim \mathrm{Unif}\{1, \dots, \max(n(x), 1)\}
```

$p$ は job の有効性を決定する。$p'$ は、$p'$ 自身の採否を決定するために追加する。主のカナリアは、全ての回 $k = 1, \dots, \mathrm{ROUNDS}$ の job に追加する（`censor.new_job`）。

### 写しへの挿入

$\mathrm{ins}(y, p)$ は、$\mathrm{par}(y)$ の位置 $\min(\mathrm{at}(p), n(y))$ に、$\mathrm{text}(p)$ を段落として入れた文章である。エディターが参照する写し $x_j$ は、試行中のカナリアを先に追加して作成する。

```math
x_j = \mathrm{ins}\bigl(\mathrm{ins}(x, p'),\ p\bigr)
```

$p'$ がない job では、$\mathrm{ins}(x, p') = x$ とする。$x_j$ は、エディターのプロンプトを構築するときに作成する（`censor.target_text`）。メッセージの本文と、レビューの対象のファイルは変えない。

### job の有効性

二つの文字列の重なりを、次の式で規定する。$\bar a$ は、$a$ の前後の空白を除いた文字列である。

```math
\mathrm{ov}(a, b) \iff \bar a \neq \varepsilon \ \land\ \bar b \neq \varepsilon \ \land\ \bigl(\bar a \sqsubseteq \bar b \ \lor\ \bar b \sqsubseteq \bar a\bigr)
```

カナリア $p$ の行の集合 $L(p)$ は、違反の箇所と、段落の各行である。$p'$ がない job では、$L(p') = \emptyset$ とする。

```math
L(p) = \{\mathrm{quote}(p)\} \cup \mathrm{lines}(\mathrm{text}(p))
```

$\mathcal{N}(j)$ は、$x$ で $\mathrm{at}(p)$ の位置の前後にある行の集合である（`censor.planted_neighbors`）。要素は、次の四つである。

- 位置より前の最後の見出し
- 位置から後の最初の見出し
- 位置の直前の段落の先頭行
- 位置にある段落の先頭行

W' の job では $\mathcal{N}(j) = \emptyset$ とする。job の有効性は、次の式で決定される。

```math
\mathrm{valid}(j) \iff \exists f \in \mathcal{Q}(j),\ \exists \ell \in L(p) \cup \mathcal{N}_F(j) :\ \mathrm{ov}(q(f), \ell), \qquad
\mathcal{N}_F(j) = \begin{cases} \mathcal{N}(j) & c(j) = F \\ \emptyset & c(j) \neq F \end{cases}
```

全ての種類で、段落のどの行を引いた指摘も、カナリアに気付いた指摘と扱う。違反の箇所を一行に決めにくい、数行の F のカナリアがあるからである。F のエディターは、カナリアで崩れた構成を、カナリアの外の行を引いて指摘する。そのため、F では前後の行を引いた指摘も、気付いた指摘と扱う。

### ライターに返す指摘

ライターに返す指摘 $\mathcal{Q}'(j)$ は、カナリアの行と前後の行を引いた指摘を除いた集合である。

```math
\mathcal{Q}'(j) = \bigl\{\, f \in \mathcal{Q}(j) :\ \neg\,\exists \ell \in L(p) \cup L(p') \cup \mathcal{N}(j) :\ \mathrm{ov}(q(f), \ell) \,\bigr\}
```

N の job では、$\mathcal{N}(j)$ は除く行に入り、有効性の式には入らない。

### 試行中のカナリアの記録

$\mathrm{valid}(j)$ が真で、$p'$ の状態が trial のとき、$p'$ への気付きを記録する（`canary.record_trial`）。式の $\mathcal{Q}(j)$ は、除く前の指摘の集合である。$[\varphi]$ は、$\varphi$ が真なら 1、偽なら 0 である。

```math
\mathrm{hit} \iff \exists f \in \mathcal{Q}(j),\ \exists \ell \in L(p') :\ \mathrm{ov}(q(f), \ell), \qquad
h'(p') = h(p') + [\mathrm{hit}], \qquad \mu'(p') = \mu(p') + [\neg\,\mathrm{hit}]
```

$\mathrm{valid}(j)$ が偽の job では、$p'$ を記録しない。状態の遷移は「生成的カナリア」の節にある。

### 再実行と回の結果

$\mathrm{valid}(j)$ が偽の job は、状態が missed になる。$r(j) < \mathrm{RETRIES}$ なら、管理システムは新しい job $j^{+}$ を作成する。$j^{+}$ の回と種類は $j$ と同じで、$r(j^{+}) = r(j) + 1$ である。$j^{+}$ のカナリアは、上の式で再選択する。$j$ の結果は、$j^{+}$ の結果に置き換わる。

回 $k$ の結果は、カナリアを作成する job を除き、全ての job の状態が done か missed になった時点で決定される（`censor.settle`）。$j^{*}_c$ は、回 $k$ の種類 $c$ の job のうち、$r$ が最大の job である。

```math
\mathcal{V}_k = \bigcup_{c \in C} \mathcal{Q}'(j^{*}_c), \qquad \mathrm{missed}_k \iff \exists c \in C :\ \neg\,\mathrm{valid}(j^{*}_c)
```

メッセージ $m$ とレビュー $v$ の状態は、次の式で決定される（`censor.finish_message`、`finish_review`）。

```math
\mathrm{state}(m) = \begin{cases} \text{送信済み} & \mathcal{V}_k = \emptyset \ \land\ \neg\,\mathrm{missed}_k \\ \text{確認待ち} & (\mathcal{V}_k \neq \emptyset \ \lor\ \mathrm{missed}_k) \ \land\ (k \ge \mathrm{ROUNDS} \ \lor\ \mathrm{missed}_k) \\ \text{差戻し} & \text{それ以外} \end{cases}
```

```math
\mathrm{state}(v) = \begin{cases} \text{完了} & \mathcal{V}_k = \emptyset \ \land\ \neg\,\mathrm{missed}_k \\ \text{確認待ち} & \mathrm{missed}_k \\ \text{対応中} & \text{それ以外} \end{cases}
```

4 回目の job にもカナリアを追加するので、4 回目で見逃しが残ったメッセージは確認待ちになる。4 回目のメッセージを送信するのは、見逃しがなく、指摘が空の結果が出たときである。

## 提出の前のカナリアの除去

管理システムは、回の結果を決定した後、状態を変える前に、対象からカナリアの段落を取り除く（`censor.remove_canaries`）。対象 $t$ の、カナリアを作成する job を除いた全ての回の job の集合を $\mathcal{J}(t)$ とする。取り除く候補は、それらの job の全てのカナリアである。

```math
\Pi(t) = \{\, p(j) : j \in \mathcal{J}(t) \,\} \cup \{\, p'(j) : j \in \mathcal{J}(t) \,\}
```

$y$ は、保存されたメッセージの本文か、レビューの対象の各ファイルの本文である。レビューでは、ファイルがないパスと、バイナリーのファイルを除く。$y$ に段落の文が入ったカナリアの集合 $\Pi_y = \{\, p \in \Pi(t) : \mathrm{text}(p) \sqsubseteq y \,\}$ の各要素を、$t_1, \dots, t_m$ の順に取り除く。$t_i = \mathrm{text}(p_i)$ とする。

```math
\mathrm{strip}(y) = \mathrm{del}_{t_m} \circ \cdots \circ \mathrm{del}_{t_1}(y), \qquad
\mathrm{del}_{t}(y) = \mathrm{rm}\bigl(t,\ \mathrm{rm}(t\beta,\ \mathrm{rm}(\beta t,\ y))\bigr)
```

$\beta$ は、段落を区切る 2 個の改行である。$\mathrm{rm}(s, y)$ は、$y$ から $s$ の出現を全て除いた文字列である。$|\Pi_y| > 0$ のとき、管理システムは $\mathrm{strip}(y)$ を書き戻し、events に canary_removed を追加する。値は、メッセージの ID か、レビューの ID とパスと、$n = |\Pi_y|$ である。

カナリアは写し $x_j$ に入り、$y$ には入らない。そのため、普通は $\Pi_y = \emptyset$ で、$y$ は変わらない。$y$ が変わるのは、写しの文がメッセージかファイルに入ったときである。

## ジャッジのカナリア

### プロンプトに列挙する反論

ライターが Agent ツールで `rebut:ID` のジャッジを起動すると、PreToolUse のフックが $\rho$ の状態を launched にし、判定を空にする。続いて `canary.attach_judge` が、次の 2 個の処理をする。

1. canary_of が $\rho$ の行のうち、状態が done 以外の行を、状態 done、判定「置換」にする。
2. 主のカナリア $\kappa_0$ と、試行中のカナリア $\kappa_1$ を、canary_of が $\rho$ の反論の行として追加する。行の状態は launched である。

カナリアの指摘と段落は、ルールベースのエディターのカナリア $b \sim \mathrm{Unif}\bigl(\bigcup_{c \in C} B_c^{\mathrm{rule}}\bigr)$ から作成する。指摘の引用とルールは $b$ のもので、重大度は Minor である。カナリアの段落は $\mathrm{text}(b)$ である。理由は、カナリアのソースで決定される。

```math
\mathrm{reason}(\kappa_0) \sim \begin{cases} \mathrm{reason}\bigl(\mathrm{Unif}(G_J^{\mathrm{active}})\bigr) & \text{確率 } 1/2\text{、ただし } G_J^{\mathrm{active}} \neq \emptyset \\ \mathrm{Unif}(R_J^{\mathrm{rule}}) & \text{それ以外} \end{cases}, \qquad
\mathrm{reason}(\kappa_1) \sim \mathrm{reason}\bigl(\mathrm{Unif}(G_J^{\mathrm{trial}})\bigr)
```

$\kappa_1$ は、$G_J^{\mathrm{trial}} \neq \emptyset$ のときに追加する。ジャッジのプロンプト（`censor.judge_prompt`）は、反論の列 $(\rho, \kappa_0, \kappa_1)$ を一様な順列で並べ替え、1 から番号を付ける。カナリアの節には、カナリアの段落を対象として入れる。プロンプトは、反論が互いに独立していると記載し、全ての反論に waso_judgment を 1 回ずつ呼ぶように指示する。

### 判定を採る条件

waso_judgment の判定は、「認める」か「却下」である。管理システムは、カナリアの行を done にし、$\rho$ を judged にする。$K(\rho)$ は、canary_of が $\rho$ で、判定が「置換」以外の行の集合である。判定を採るかは、$\rho$ と $K(\rho)$ の全てに判定が来たときに決定される（`canary.judge_outcome`）。

```math
\mathrm{valid}(\rho) \iff \forall \kappa \in K(\rho) :\ \mathrm{role}(\kappa) = \text{main} \implies \mathrm{decision}(\kappa) = \text{却下}
```

$\mathrm{valid}(\rho)$ が真なら、ジャッジは主のカナリアを全て却下した。このとき、試行中のカナリアの判定を記録する。

### 再実行

$\rho$ の次の状態は、次の式で決定される（`censor.settle_judgment`）。$r(\rho)$ は、表 rebuttals の列 retry である。

| 条件 | 状態 | 判定 | 列 valid |
|---|---|---|---|
| $\mathrm{valid}(\rho)$ | done | ジャッジの判定 | 1 |
| $\neg\,\mathrm{valid}(\rho) \land r(\rho) < \mathrm{RETRIES}$ | ready、$r$ を 1 増やす | 空 | 0 |
| $\neg\,\mathrm{valid}(\rho) \land r(\rho) \ge \mathrm{RETRIES}$ | done | 却下 | 0 |

最後の行では、判定の理由を「ジャッジが明らかに誤った反論を認めたので、判定を採らなかった。指摘は残る。」にする。どの行でも、events に judgment_settled を追加する。状態が ready の $\rho$ は、ライターが新しいジャッジを起動するのを待つ。

### 本物の反論とカナリアの行の状態の遷移

| 行 | 遷移 | 遷移を起こすもの |
|---|---|---|
| $\rho$ | ready → launched | Agent の PreToolUse |
| $\rho$ | launched、judged → launched | 前に起動したジャッジが動いていないときの Agent の PreToolUse |
| $\rho$ | launched → judged | $\rho$ への waso_judgment |
| $\rho$ | judged → done | 上の表の 1 行目と 3 行目 |
| $\rho$ | judged → ready | 上の表の 2 行目 |
| $\rho$ | ready、launched → done（置換） | 同じ指摘への反論の再送信 |
| $\kappa$ | launched → done | $\kappa$ への waso_judgment |
| $\kappa$ | launched → done（置換） | $\rho$ のジャッジの起動 |

judged の $\rho$ は、レビューの次の回への移行を阻止する（`censor.open_review`）。

## 生成的カナリア

### カナリアを作成する job

メッセージの検閲の回と、レビューの検閲の回を開始するとき、管理システムは、担当 $c \in C \cup \{J\}$ ごとに次の式を計算する（`canary.needs_generation`）。

```math
\mathrm{needs}(c) \iff |G_c^{\mathrm{active}}| + |G_c^{\mathrm{trial}}| < \mathrm{POOL} \ \land\ \neg\,\exists j :\ \mathrm{session}(j) = s \land c(j) = c \land \mathrm{gen}(j) = \mathrm{kind}(c) \land \mathrm{state}(j) \in \{\text{ready}, \text{launched}\}
```

$\mathrm{kind}(c)$ は、$c \in C$ なら editor、$c = J$ なら judge である。$\mathrm{gen}(j)$ は、job の列 planted の値 generate である。$\mathrm{needs}(c)$ が真の担当に、planted が $\{\text{generate}: \mathrm{kind}(c)\}$ の job を追加する（`canary.generation_jobs`）。この job は、エディターの job と一緒に、起動する job として返る。回の結果は、この job を待たない。

### プロンプト

エディターのカナリアを作成するプロンプトには、次のものを追加する。

- 担当するルールのうち 1 個に違反する段落を GENERATE 個作る指示。1 個の段落には、違反を 1 個入れる。段落の長さは、下の形のテストで 600 字以下に決定される
- 担当するルールの本文
- ルールベースのカナリアの例 5 個まで

ジャッジのカナリアを作成するプロンプトは、明らかに却下すべき反論の理由を GENERATE 個作るように指示し、$R_J^{\mathrm{rule}}$ の全てを例に追加する。引用の誤り、原文にない内容、ルールの範囲の外のように、正しい反論になる理由は作らせない。どちらのプロンプトも、結果を waso_verdict で 1 回返させる。

### 形の検査

管理システムは、返った項目 $i$ のうち、次の式が真の項目を、状態 trial で表 canaries に追加する（`canary.valid_item`、`accept_generated`）。$R_c$ は担当 $c$ のルール ID の集合で、$G$ は構成の規則のルール ID の集合である。

```math
\mathrm{ok}(i) \iff \begin{cases} \overline{\mathrm{reason}(i)} \neq \varepsilon & c = J \\ \mathrm{quote}(i) \neq \varepsilon \ \land\ \mathrm{quote}(i) \sqsubseteq \mathrm{text}(i) \ \land\ \mathrm{rule}(i) \in R_c \cup [c = F]\,G \ \land\ |\mathrm{text}(i)| \le 600 & c \in C \end{cases}
```

$[c = F]\,G$ は、$c = F$ なら $G$、ほかの担当では空集合である。カナリアを作成する job は、状態 done、列 valid が 1 になり、events に canary_generated が入る。

### 状態の遷移

| 種類 | 遷移 | 条件 |
|---|---|---|
| editor | trial → active | $h' \ge \mathrm{PROMOTE}$ |
| editor | trial → rejected | $h' < \mathrm{PROMOTE} \land \mu' \ge \mathrm{DROP}$ |
| judge | trial → active | $\mathrm{valid}(\rho)$ の反論で、ジャッジが $\kappa_1$ を却下し、$h + 1 \ge \mathrm{PROMOTE}$ になった |
| judge | trial → rejected | $\mathrm{valid}(\rho)$ の反論で、ジャッジが $\kappa_1$ を認めた |

ジャッジのカナリアは、明らかに誤った反論の理由である。そのため、1 回でも認められたら不採用にする。active と rejected の状態からの遷移はない。表 canaries にはセッションの列がないので、生成的カナリアは、同じ状態のデータベースの全てのセッションで共有する。

## 残る点

次の 2 点は、今のコードの動作である。

- $K(\rho)$ は、前の起動で判定が来たカナリアの行も含む。`attach_judge` が置換にする行は、判定の来ていない行だからである。そのため、ジャッジが主のカナリアを一度認めると、後の起動でも $\mathrm{valid}(\rho)$ は偽になり、RETRIES 回の後に $\rho$ は却下になる。
- $\mathcal{N}(j)$ は、カナリアを追加する前の $x$ の位置で計算する。$\mathrm{at}(p') \le \mathrm{at}(p)$ のとき、$x_j$ で主のカナリアの前後にある段落は、$\mathcal{N}(j)$ の段落と一つずれる。このとき、カナリアの直前の見出しを引いた F の指摘は $\mathcal{Q}'(j)$ に残り、ライターに返る。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版。全ての回へのカナリアの埋め込み、提出の前の除去、ジャッジのカナリア、生成的カナリアを規定した。統計は、主題を分離するために stats.md に置いた |
