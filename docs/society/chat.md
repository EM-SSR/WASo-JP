# 人間との対話の定式化

## 範囲

このドキュメントは、[formalization.md](formalization.md)「フックと強制」の表のうち、次の四つの仕組みを式と表で規定する。実装は src/WASo-JP-harness/society の chat.py、hooks.py、tools.py にあり、試験は tests/test_chat.py にある。

- 人間に向けた文の校閲（chat.py、hooks.py の `watch_chat` と `rewrite`）
- 終了の制限（hooks.py の `on_stop`）
- 待機（tools.py の `t_wait`）
- 終わりの通知（hooks.py の `end_notified`）

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization.md](formalization.md) | 強いルールの検査 $\hat V_S$、禁止の語 $P_{\mathrm{lex}}$、フックと強制の表 |
| [state-machine.md](state-machine.md) | 表 agents と sessions、管理システムの API |
| [敬語の指針](../sources/standards/documentation/writing/bunka-2007-keigo-guidelines.txt) | 文化審議会答申（2007 年 2 月 2 日）。敬語の種類と形、二重敬語、自分側に付ける「お」「御」 |

## 人間に向けた文の校閲

ユーザーは 2026-11-28 に、人間と対話するエージェントに、尊敬語と謙譲語を使用した敬語を求めた。禁止は、次の三つである。

- 丁寧語だけの文
- 常体の文
- 英語の語

エージェントの間の文は、丁寧語以下でもよい。校閲は、society/chat.py と、society/hooks.py の `watch_chat` と `rewrite` が行う。

### 対象の集合

```math
X_h = Y_o \cup Y_Q \cup Y_{\mathrm{rep}}
```

| 記号 | 文 | 校閲する時点 |
|---|---|---|
| $Y_o$ | $o$ がチャットに記載したテキストのまとまり。会話の記録は、JSON Lines の形式のファイルである。$Y_o$ の要素は、`type` が assistant で `isSidechain` が偽の行の中にあり、`type` が text の要素である | $o$ の PreToolUse（ToolSearch と waso_rewrite を除く。）と Stop |
| $Y_Q$ | AskUserQuestion の `question` と、選択肢ごとの `label` と `description` を、空行でつないだ文 | AskUserQuestion の PreToolUse |
| $Y_{\mathrm{rep}}$ | waso_report の `content` | waso_report の PreToolUse |

エージェントの間の文（`send`、`post`）と、サブエージェントの文は、$X_h$ に入らない。会話の記録で `isSidechain` が真の行と、`agent_id` のあるフックのイベントには、サブエージェントの文がある。ToolSearch を除くのは、$o$ が waso_rewrite を読み込むのに使用するからである。

### 検査

文 $x$ の所見の集合 $\Phi(x)$ は、次の式で決定される。

```math
\Phi(x) = \{\, f \in \mathrm{lint}(x) : \lnot\, \mathrm{rebuttable}(f) \,\} \ \cup\ \mathrm{prohibited}(x) \ \cup\ \mathrm{latin}(x) \ \cup\ \mathrm{level}(x) \ \cup\ \mathrm{misuse}(x)
```

- $\mathrm{lint}(x)$ は、textlint を含む lint の指摘である。lint の常用漢字表の外の漢字の指摘は、全て除く。この指摘は固有名詞のときに反論できるので、全てに `rebuttable` の印が付いている。
- 珍しい語の判定（$s(q) > \theta$）は、$\Phi$ に追加しない。$o$ のチャットのテキストと AskUserQuestion には、`keep` を記載する入力がないからである。
- lint を実行できないとき、$\mathrm{lint}(x) = \emptyset$ とし、標準エラー出力に記録する。所見にすると、改訂しても拒否が続くからである。
- $\mathrm{prohibited}(x)$ は、$P_{\mathrm{lex}}$ の語の指摘である。
- waso_report の `content` では、$\Phi(x)$ に、`keep` を適用した $\hat V_S(x)$ を加える。

残りの 3 個の検査は、$\mathrm{prose}(x)$ を参照する。$\mathrm{prose}(x)$ は、$x$ の次のものを空白に替えた文で、文字の位置は $x$ と同じである。

- コード
- 数式
- URL
- markdown の記号

| 検査 | 所見になる条件 |
|---|---|
| latin | $\mathrm{prose}(x)$ の中で `[A-Za-z][A-Za-z0-9+#.\-]*` に該当し、末尾の「.」と「-」を除いた語 $v$ が、次のどれでもないとき。data/latin-names.tsv の名前、単位（B、KB、MB、GB、TB、ms、s、h、mm、cm、m、kg）、数字を含む語（規格の番号など） |
| keigo-level | 平仮名を含む文 $\sigma$ が、下の $\mathrm{level}$ の式を満たすとき |
| keigo-misuse | 文 $\sigma$ に、下の表の $Z_1$、$Z_2$、$Z_3$ のどれかの形があるとき。形ごとに 1 件の所見になる |

文 $\sigma$ は、$\mathrm{prose}(x)$ の中の文字の列である。$\sigma$ は改行を含まず、末尾に「。」「？」「！」「?」「!」のどれかがある。最後の節 $\mathrm{pred}(\sigma)$ は、次の手順で作成する。

1. 文末の「。」「？」「！」「?」「!」を除く。
2. 末尾の括弧書き（「（…）」と「(…)」）と、閉じかぎ括弧（「」」と「』」）を、なくなるまで除く。
3. 最後の読点「、」より後の部分を取る。

```math
\sigma \in \mathrm{level}(x) \iff \lnot\, \mathrm{ends}\bigl(\mathrm{pred}(\sigma), L_{\mathrm{pol}}\bigr) \ \lor\ \lnot\, \mathrm{has}\bigl(\mathrm{pred}(\sigma), K_{\mathrm{kei}}\bigr)
```

$\mathrm{ends}(y, L)$ は、$y$ の末尾が $L$ のどれかの形であることである。$\mathrm{has}(y, K_{\mathrm{kei}})$ は、$y$ が $K_{\mathrm{kei}}$ のどれかの形を含むことである。左の項が真の文は「常体」、左の項が偽で右の項が真の文は「丁寧語だけ」の所見になる。

```math
L_{\mathrm{pol}} = \{\text{ます}, \text{ました}, \text{ません}, \text{ませんでした}, \text{です}, \text{でした}, \text{でしょう}, \text{ましょう}, \text{ください}, \text{くださいませ}, \text{ませ}\} \cdot \{\varepsilon, \text{か}, \text{ね}, \text{よ}\}
```

$L_{\mathrm{pol}}$ は、丁寧語の文末の形である（敬語の指針 第 2 章 第 1「敬語の種類と働き」の 4「丁寧語」）。$K_{\mathrm{kei}}$ の形と、敬語の指針の箇所は、次のとおりである。

| $K_{\mathrm{kei}}$ の形 | 種類 | 敬語の指針の箇所 |
|---|---|---|
| いらっしゃ、おっしゃ、なさ、くださ、下さ、召し、ご覧、になり、になっ、られ | 尊敬語 | 第 2 章 第 2「敬語の形」の 1「尊敬語」。特定形の「いらっしゃる」「おっしゃる」「なさる」「召し上がる」「下さる」、一般形の「お(ご)……になる」「……(ら)れる」「お(ご)……くださる」、補足アの「御覧になる」 |
| 伺、申し、存じ、差し上げ、いただ、頂、拝 | 謙譲語Ⅰ | 第 2 章 第 2 の 2「謙譲語Ⅰ」。特定形の「伺う」「申し上げる」「存じ上げる」「差し上げる」「頂く」「拝見する」、一般形の「……ていただく」「お(ご)……いただく」 |
| 参り、いたし、致し、おり（「とおり」を除く。）、申し、存じ | 謙譲語Ⅱ（丁重語） | 第 2 章 第 2 の 3「謙譲語Ⅱ（丁重語）」。特定形の「参る」「申す」「いたす」「おる」「存じる」、一般形の「……いたす」 |
| ござい | 丁寧語 | 第 2 章 第 1 の 4「丁寧語」の解説。「(で)ございます」を、「です」「ます」より丁寧さの度合いが高い敬語とする。補足は、謙譲語Ⅱと同程度に丁重な表現とする |
| 承、かしこまり、よろし、いかが | 改まった語 | 第 2 章の形の一覧にない。実装が加えた形である |

| 記号 | 形 | 所見 | 敬語の指針の箇所 |
|---|---|---|---|
| $Z_1$ | おっしゃられ、いらっしゃられ、ご覧になられ、お見えになられ、「お」＋漢字か平仮名の 1〜6 字＋「になられ」 | 二重敬語である | 第 2 章 第 2 の 6「二つ以上の種類の敬語にわたる問題」の (2)「「二重敬語」とその適否」。一つの語に同じ種類の敬語を二重に使用したものを二重敬語とし、一般に適切ではないとする。例は「お読みになられる」である |
| $Z_2$ | 拝見させていただ、伺わせていただ、申し上げさせていただ | 謙譲語を重ねた形である | 同じ (2) の定義を、謙譲語Ⅰに適用した形である。「拝見する」「伺う」「申し上げる」は謙譲語Ⅰの特定形で、「……ていただく」は謙譲語Ⅰの一般形である（第 2 章 第 2 の 2）。(2) の例は、尊敬語だけである |
| $Z_3$ | 「私」「わたくし」「当方」「メインエージェント」＋「の」＋「お」か「ご」 | 自分の側の物事に「お」「ご」を付けている | 第 3 章 第 2「敬語の適切な選択の方法」の 4「自分側に「お・御」を付ける問題」の解説。「私のお考え」「私の御旅行」のように、自分側の物事を立てる形を誤用とする |

### 監視の状態

管理システムは、セッション $\zeta$ ごとに、表 chat_watch に次の組 $w_\zeta$ を保持する。

```math
w_\zeta = (\mathit{path},\ \omega,\ \Phi_\zeta,\ t_{\mathrm{acc}})
```

| 記号 | 列 | 意味 |
|---|---|---|
| $\mathit{path}$ | path | 会話の記録を記載したファイルのパス |
| $\omega$ | offset | 参照した位置（バイト）。この位置より前の行は、もう参照しない |
| $\Phi_\zeta$ | pending | 改訂を待つ所見。空のとき NULL である |
| $t_{\mathrm{acc}}$ | accepted | waso_rewrite が改訂を受け付けた時刻（UTC の ISO 8601、ミリ秒まで）。受付がないとき NULL である |

**校閲（`watch`）**　$o$ の PreToolUse と Stop のたびに、フックは、入力の `transcript_path` $\pi_{\mathrm{in}}$ と、そのファイルの大きさ $z$ から、読み込みを開始する位置 $\omega_0$ を決定する。

```math
\omega_0 = \begin{cases} \omega & (\mathit{path} = \pi_{\mathrm{in}} \ \land\ \omega \le z) \\ z & (\text{それ以外}) \end{cases}
```

初めて参照する記録では $\omega_0 = z$ になるので、それまでの行は校閲しない。$\omega_0$ から最後の改行までの行の列を $\Lambda$ とする。校閲するまとまりの列 $(x_1, \dots, x_n)$ は、次の順に並べ、空白だけのまとまりを除いた列である。

1. $\Lambda$ の行のうち、$Y_o$ の条件を満たし、`timestamp` が $t_{\mathrm{acc}}$ より後の行の、テキストのまとまり
2. 入力の `last_assistant_message`（$y_{\mathrm{last}}$）。1 の列に同じ文があるときは除く
3. AskUserQuestion の文 $y_Q \in Y_Q$

```math
\Phi_\zeta' = \begin{cases} \Phi(x_n) & (n \ge 1) \\ \Phi_\zeta & (n = 0) \end{cases}, \qquad
\omega' = \omega_0 + |\Lambda|, \qquad \mathit{path}' = \pi_{\mathrm{in}}, \qquad t_{\mathrm{acc}}' = t_{\mathrm{acc}}
```

$|\Lambda|$ は、$\Lambda$ のバイト数である。記録のファイルがないときは、$\mathit{path}$ と $\omega$ を変えない。$\Phi_\zeta' \neq \emptyset$ のとき、フックは、PreToolUse を `deny`、Stop を `block` にし、理由に $\Phi_\zeta'$ を記載する。表 events には chat_reject を追加する。

$\Phi_\zeta'$ は、列の最後のまとまり $x_n$ だけで決定される。違反のまとまりの後に、違反のないまとまりがあれば、前の違反は改訂されたものとして扱う。会話の記録の書き込みはツールの呼出しより遅延することがあり、違反のまとまりと改訂のまとまりが、一度に現れるからである。

**改訂（`rewrite`）**　$o$ が waso_rewrite を文 $x$ で呼ぶと、PreToolUse のフックは、hooks.py の `handle` の中で、ほかの判定より先に $\Phi(x)$ を求める。

```math
\Phi(x) \neq \emptyset \implies \text{deny},\quad w_\zeta' = w_\zeta
```

```math
\Phi(x) = \emptyset \implies \text{allow},\quad \Phi_\zeta' = \emptyset,\quad t_{\mathrm{acc}}' = t_{\mathrm{now}},\quad (\mathit{path}', \omega') = (\mathit{path}, \omega)
```

受け付けたとき、表 events には chat_rewrite を追加する。$t_{\mathrm{acc}}'$ 以前の時刻の行は、後で記録に現れても、1 の列に入らない。

### 既知の限界

- 会話の記録の書き込みは、ツールの呼出しより遅延することがある。waso_rewrite で受け付けた時刻より前のまとまりは、校閲しない。
- $Z_3$ は、「私のお菓子」のような美化語にも該当する。敬語の指針の同じ解説は、美化語と、謙譲語Ⅰの「お待ちする」に、問題がないとする。

## 終了の制限、待機、終わりの通知

ユーザーは、管理 GUI（Graphical User Interface）の「終了を許可」がないときに、$o$ が応答を終了しないことを求めた。$o$ は、人間に決定してもらうことを AskUserQuestion で聞き、サブエージェントの結果と人間の指示を waso_wait で待つ。終了の制限と待機は、作業中のサブエージェントの集合を参照する。終わりの通知は、この集合からサブエージェントを除く。

### 終了の制限

表 sessions の列 grant_stop を $g_\zeta \in \{0, 1\}$ とする。

| イベント | $g_\zeta'$ |
|---|---|
| セッションの登録 | 0 |
| POST /api/grant（本体の `grant`） | `grant` が真なら 1、偽なら 0 |
| UserPromptSubmit（終わりの通知を除く。） | 0 |

$g_\zeta$ は、応答を終了しても 0 に戻らない。人間の新しい指示が、$g_\zeta$ を 0 に戻す。$o$ の Stop のフックは、次の条件が真のときだけ通す。

```math
\mathrm{stop} \iff \Phi_\zeta' = \emptyset \ \land\ g_\zeta = 1
```

$\Phi_\zeta'$ は、Stop のときの校閲（`watch`）の結果である。$\Phi_\zeta' = \emptyset$ で $g_\zeta = 0$ のとき、差戻しの理由 $\rho$ は次のように決定される。

```math
\rho = \begin{cases} N_o & (N_o \neq \emptyset) \\ \rho_1 \cdots \rho_4 \cdot \rho_{\mathrm{rule}} & (N_o = \emptyset) \end{cases}
```

$N_o$ は、$o$ への知らせの文で、PostToolUse の `additionalContext` と同じ文である。理由に記載した知らせは、配達済みにする。$N_o$ には、次の三つが入る。

- 新しいメッセージ
- 管理 GUI からの人間の指示
- 確認待ちのメッセージ

$\rho_1$ から $\rho_4$ は、条件が真のものだけを、この順に列挙する。

| 記号 | 理由 | 条件 |
|---|---|---|
| $\rho_1$ | 作業中のサブエージェントの名前と、結果を waso_wait で待つこと | 作業中のサブエージェントがある |
| $\rho_2$ | 閉じていないタスクの一覧 | 状態が完了でも取下げでもないタスクがある |
| $\rho_3$ | 結果を待つエディターの job の数 | 状態が ready か launched の job がある |
| $\rho_4$ | 最後の応答が、承認された報告と一致しないこと | $y_{\mathrm{last}} \neq \varepsilon$ で、空白を除いて $y_{\mathrm{last}}$ と一致する `report` の文がない |
| $\rho_{\mathrm{rule}}$ | 「終了を許可」まで応答を終了しないこと、AskUserQuestion で聞くこと、waso_wait で待つこと | 常に |

### 待機

waso_wait は、$o$ だけが呼べる。ほかのエージェントが呼ぶと、ツールの誤りを返す。秒数 $n_w$（既定値は 270）で呼ぶと、待つ時間の最大値 $T_{\max}$ は次の値になる。

```math
T_{\max} = \min\bigl(\max(\lfloor n_w \rfloor,\ 1),\ 270\bigr)\ \text{秒}
```

$R(t)$ は、時刻 $t$ に作業中のサブエージェントの名前の列である。役割がオーケストレーターでなく、表 agents の状態が作業中のエージェントを、名前の順に列挙する。$\mathrm{news}(t)$ は、次のどれかがあるとき真である。

- $o$ 宛ての、行為が send で、送信済みで、未配達のメッセージ
- 配達を待つ人間の指示
- $o$ 以外が送信した、確認待ちで未配達のメッセージ

waso_wait は、開始の時刻 $t_0$ から 2 秒ごとに、次の条件を調査する。返る時刻 $t_1$ は、条件が最初に真になる時刻である。状態が変わってから返るまでの時間は、最大で 2 秒である。

```math
t_1 \ge t_0 + T_{\max} \ \lor\ R(t_1) \neq R(t_0) \ \lor\ \mathrm{news}(t_1)
```

結果の文には、次の三つを記載する。

- $R(t_0) \setminus R(t_1)$ の名前（完了したサブエージェント）
- $R(t_1)$ の名前。空のときは、作業中のサブエージェントがないこと
- $\mathrm{news}(t_1)$ が真なら、知らせがあること

知らせの本文は、PostToolUse のフックがツールの結果に添える。

最大値を 270 秒にするのは、MCP（Model Context Protocol）の中継（society/launch.py の `post`）が、1 回の POST を 300 秒で打ち切るからである。待機は、開始から $T_{\max}$ と 2 秒の和（最大で 272 秒）までに返り、300 秒の打切りより前に完了する。

### 終わりの通知

Claude Code は、サブエージェントの終わりを、ユーザーのターンの文として届ける。入力の文 $y_u$ が、先頭の空白を除いて `<agent-message` か `<task-notification` を先頭に有するとき、UserPromptSubmit のフックは、$y_u$ を終わりの通知として扱う。通知の中で `<task-id>`$i$`</task-id>` の後に `<status>`$\mathit{st}$`</status>` が続く組 $(i, \mathit{st})$ ごとに、表 agents の行 $i$ は次のように遷移する。

```math
\mathit{st} \in \{\text{completed}, \text{killed}, \text{failed}\} \ \land\ \mathit{session}(i) = \zeta \ \land\ \mathrm{state}(i) = \text{作業中}
\implies \mathrm{state}'(i) = \text{終了},\quad \mathit{ended}'(i) = t_{\mathrm{now}}
```

- 終わりの通知は、人間の指示として記録しない。$g_\zeta$ も変えない。表 events には agent_notice（文の先頭の 200 字）を追加する。
- SubagentStop のフックがサブエージェントの終了を差し戻した後も、Claude Code は通知を送信する。この遷移がないと、差し戻されたサブエージェントの行は作業中のまま残り、waso_wait の $R(t)$ と Stop の $\rho_1$ に入り続ける。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版。chat.py、hooks.py、tools.py と tests/test_chat.py の動作を、式と表で記載した |
