# WAISO の定式化

このドキュメントは、[一般化した問題](generalization.md)と[決定された点](decisions.md)から、WAISO の動作を式で規定する。実装は src/WAISO-harness に置き、この式に従う。次の三つには、WASo-JP harness（[docs/society/formalization.md](../society/formalization.md)）をそのまま使用する。

- 管理システムの $\Sigma$
- エディター
- 検閲の回

工程と成果物の状態機械には、WASo-organize-harness（[docs/organize/formalization.md](../organize/formalization.md)）を一般化して使用する。作成する順序（ブートストラップ）は [bootstrap.md](bootstrap.md) にある。

## 記号

| 記号 | 意味 |
|---|---|
| $s \in \mathcal{S}$ | 規格。$\mathcal{S}$ は [requirements.md](requirements.md) の 20 本 |
| $c$ | 箇条の番号（`7200:5.1.3` の形） |
| $\ell(c) \in \{\text{知識} < \text{無料} < \text{本文}\}$ | 根拠の水準 |
| $T$、$t$ | 用語集と、その項目 |
| $V$ | 規定の種類（要求、推奨、許容、可能）と日本語の文末の形の対応表 |
| $Q$、$q$ | 規則の集合と、その 1 件 |
| $\Phi$、$k$ | 工程の列と、工程を区切るレビュー |
| $\Delta$、$\delta$ | 成果物の集合と、その 1 件 |
| $M$、$m$ | 対応の集合と、その 1 件。対応は、規格の概念同士か、規格の概念とツールの概念の間に作成する |
| $H_{\mathrm{ap}}$ | 人間が承認する操作の集合 |

## 略語

| 略語 | 元の用語 |
|---|---|
| EARS | Easy Approach to Requirements Syntax（要求を五つの型で記載する規則） |
| ECSS | 欧州宇宙標準化協力機構 |
| SRR、PDR、CDR | システム要求レビュー、基本設計レビュー、詳細設計レビュー |
| QR、AR、ORR | 適格性確認レビュー、受入れレビュー、運用準備レビュー |
| IDT、MOD | JIS が対応国際規格と一致（identical）、修正（modified） |
| IEV | 国際電気技術用語（IEC 60050。用語に番号を付けた辞書） |
| KLC | KiCad のライブラリーの規約（KiCad Library Conventions） |
| ISO、IEC | 国際標準化機構、国際電気標準会議 |
| IPC | 電子回路の基板と組立ての規格を発行する業界団体（Global Electronics Association。旧称は Association Connecting Electronics Industries） |
| JIS | 日本産業規格 |
| ERC、DRC | 電気的な規則の検査、設計規則の検査 |

## 規格と根拠の水準

規格の情報は、版、発行元、対応する JIS の組である。版は IEC、ISO、IPC の最新版である（[requirements.md](requirements.md)「規格」）。

```math
s = (\mathit{id},\ \mathit{edition},\ \mathit{publisher},\ \mathit{jis},\ \omega_{\mathrm{jis}}), \qquad \omega_{\mathrm{jis}} \in \{\mathrm{IDT}, \mathrm{MOD}, \text{古い版}, \text{なし}\}
```

箇条ごとの水準は、参照した原文で決定される。$E(c)$ は、箇条 $c$ を参照した原文のファイルの集合である（docs/sources/standards/）。

```math
\ell(c) = \begin{cases}
\text{本文} & E(c) \text{ に、購入した本文がある} \\
\text{無料} & E(c) \text{ に、無料で入手した目次、適用範囲、用語と定義がある} \\
\text{知識} & E(c) = \emptyset
\end{cases}
```

## 用語集

用語集の項目は 7 個の値を有する（[generalization.md](generalization.md)「規格の要素と、$T$ と $Q$ を取り出す元」）。

```math
t = (\mathrm{en},\ \mathrm{ja},\ \mathrm{kind},\ c,\ \mathrm{src},\ \ell,\ \mathrm{note}), \qquad \mathrm{kind} \in \{\text{優先}, \text{許容}, \text{非推奨}\}
```

$T$ の項目は、各規格の箇条 3（用語と定義）から取る。IEC の用語には、IEV の番号を付ける。用語は無料の範囲にあるので、$\ell(t) = \text{無料}$ になる。訳語は、次の規則で選択する（決定 10）。

```math
\mathrm{ja}(t) = \begin{cases}
\mathrm{ja}_{\mathrm{JIS}}(t) & \text{JIS の定義と IEC、ISO の最新版の定義が同じ概念} \\
\text{新しい訳語} & \text{概念が違う。JIS の訳語と、二つの概念の違いを、} \mathrm{note}(t) \text{ と } M \text{ に記載する}
\end{cases}
```

$T$ と $V$ は、和訳を開始する前に版を固定する。版を上げるのは、規則の変更と同じく人間が承認する操作である。

## 規則

規則の 1 件は、次の値を有する。

- 出典：規格 $s$、箇条 $c$、水準 $\ell$
- 範囲 $r$ と、検査の対象 $y$
- 検査の述語 $\psi_q$ と、パラメーター $\theta_q$
- 状態 $\sigma_q$


```math
q = \bigl(\mathit{id},\ s,\ c,\ \ell,\ r,\ y,\ \psi_q,\ \theta_q,\ \sigma_q\bigr), \qquad r \in \{S, W', N, F\}, \qquad q(x) = \psi_q(x;\ \theta_q)
```

$r$ は、WASo-JP のルールの範囲である。$y$ は、検査の対象の種類（回路図、基板、部品表、ドキュメントなど）である。$\theta_q$ は、仕様と使用する環境から決定する値である。プリント基板の規則では、ネットクラス（電圧と電流の条件が同じネットの集まり）ごとに値を有する。$q$ が $S$ に入るのは、次の二つが成り立つときである（[generalization.md](generalization.md)「規則の述語とパラメーター、判定の分担の方法」）。

- 判定が、次のどれかで決定される。
  - 一覧の照合
  - 集合の比較
  - 表と式の計算
  - 文法の検査
- $\theta_q$ が、理由と共に記録されている。

指摘の扱いは、水準で決定される（決定 7）。

```math
\mathrm{act}(q) = \begin{cases} \text{差戻し} & \ell(q) \ge \text{無料} \\ \text{注意} & \ell(q) = \text{知識} \end{cases}, \qquad
\hat V_Q(\delta) = \{\, (q,\ s,\ c,\ \ell,\ \mathrm{act}(q),\ \text{箇所}) : q(\delta) \text{ が偽} \,\}
```

差戻しの指摘が残る成果物は、レビューを通らない。注意の指摘は、管理 GUI（グラフィカルユーザーインターフェース）の成果物の欄に数で出力する。テストは再現率を優先する（決定 6）。$r \ne S$ の規則は 2 段で判定する。1 段目でプログラムが、再現率を優先して候補を抽出し、2 段目で LLM（大規模言語モデル）のエディターが候補から違反を選択する。誤った指摘は、ライターの反論とジャッジで落とす。

規則の状態は、次の状態機械（状態と、状態の移り方の図）に従う。規則を提案から承認に移す操作と、承認した規則を変える操作は、人間が管理 GUI で行う（決定 11）。

```mermaid
stateDiagram-v2
  [*] --> 提案
  提案 --> 承認: 人間
  提案 --> 廃止
  承認 --> 要確認: raise(s) か版の更新
  要確認 --> 承認: 人間
  承認 --> 廃止: 人間
```

### 強いルールのテスト

$S$ の規則は、次の 6 種類のテストで実装する。

| 種類 | 対象 $y$ | 判定 | 主な規格 |
|---|---|---|---|
| ERC、DRC | 回路図、基板 | kicad-cli の結果。値は $\theta_q$ から KiCad のカスタムの規則に出力する（決定 5） | IPC-2221、IPC-2152、IPC-7352 |
| 導体の幅と間隔 | 基板 | $\theta_q$（電圧、電流、許す温度上昇、被覆）から表と式で下限を計算し、DRC の規則にする | IPC-2221、IPC-2152 |
| 参照指定 | 回路図 | 参照指定のクラスが IEC 81346-2 のコード表に載っていて、参照指定が回路図の中で一意である（決定 3） | IEC 81346-1、81346-2 |
| 表題欄 | ドキュメント、回路図 | ISO 7200 の箇条 5 のデータフィールドが、ドキュメントのヘッダーにある | ISO 7200 |
| ドキュメントの種類 | ドキュメント | ドキュメントの種類が ISO 29845 の種類の一覧にある | ISO 29845 |
| 要求の文 | 要求仕様 | 要求の文が $V$ の要求の形で終わり、ID を有する。EARS の型に合わない文と、弱い語は候補として $W'$ に提供する | ISO/IEC/IEEE 29148 |

ランドパターンは IPC-7352 を基準にし、KLC の値を $\theta_q$ の既定にする（決定 2）。

## 工程と成果物

工程の列は ECSS のレビューの列である（決定 1）。

```math
\Phi = (\mathrm{SRR},\ \mathrm{PDR},\ \mathrm{CDR},\ \mathrm{QR},\ \mathrm{AR},\ \mathrm{ORR})
```

成果物は、ISO/IEC/IEEE 15289 の情報項目を単位にし、15288 の工程を属性に有する。成果物は、レビュー $k$ ごとに、そのレビューに提出するか（$\mathrm{req}(\delta, k)$）と、求める成熟度（$\mu(\delta, k)$）を有する。

```math
\delta = (\mathit{code},\ \mathit{title},\ g(\delta),\ p_{15288}(\delta),\ \mathrm{req}(\delta, \cdot),\ \mu(\delta, \cdot)), \qquad
\varphi(\delta) = \min\{\, k : \mathrm{req}(\delta, k) = 1 \,\}
```

$g(\delta)$ は、15289 の汎用の型（記述、計画、方針、手順、報告、要求、仕様、記録）である。成熟度は $\mu(\delta, k) \in \{\text{Initial}, \text{Preliminary}, \text{Baseline}, \text{Updated}, \text{Final}\}$ である。成果物の状態 $\sigma(\delta)$（未着手、作成中、レビュー中、承認、要更新、除外）と、規則 P-2（除外の理由）と P-4（来歴の追跡）は、WASo-organize-harness の規定のまま使用する。レビューを通る条件は、WASo-organize-harness の P-3（レビューの通過）を成熟度で広げた形である。$\hat\mu(\delta)$ は、承認したときに付けた成熟度である。

```math
\mathrm{pass}(k) \iff \forall \delta :\ \mathrm{req}(\delta, k) = 1 \Rightarrow \bigl(\sigma(\delta) = \text{承認} \land \hat\mu(\delta) \ge \mu(\delta, k)\bigr) \lor \sigma(\delta) = \text{除外}
```

WASo-organize-harness の ECSS の表は、$\mathrm{req}(\delta, k) = [k = \varphi(\delta)]$、$\mu = \text{Final}$ の場合に該当する。そこで WAISO は、WASo-organize-harness の工程のモデルを、各ハーネスが提供するデータに変える。WAISO 自身は、自分のモデルの表を提供する。

成果物のトレース $\tau(\delta)$ には、上流の成果物のファイルに加え、$\delta$ を検査した規則のファイルを追加する。これで、規則の変更も P-4 で「要更新」を起こす。

### 回路とドキュメントの成果物

回路の設計は、次の列で成果物を作成する（決定 4、5）。

```math
\text{SKiDL の Python} \xrightarrow{\ \text{実行}\ } (\text{.kicad\_sch},\ \text{ネットリスト}) \xrightarrow{\ \text{ERC}\ } \text{基板 .kicad\_pcb} \xrightarrow{\ \text{DRC}\ } \text{製造のデータ}
```

製造のデータ（ガーバー、ドリル、部品表、実装の座標）の出力は、取り消せない操作として $H_{\mathrm{ap}}$ に追加する（決定 11）。

ドキュメントの成果物は qmd（Quarto の Markdown）で記載し、YAML のヘッダーに ISO 7200 のデータフィールドを有する。描画は Quarto で行う（決定 13）。

## 規格同士の対応

規格同士の対応 $M$ は、ある規格の概念が、別の規格かツールのどの概念に該当するかを記録する。1 件の対応は、次の組である。

```math
m = (a,\ b,\ \gamma,\ \omega,\ \mathrm{src}), \qquad \omega \in \{\text{subset of}, \text{intersects with}, \text{equal}, \text{superset of}, \text{no relationship}\}
```

$a$ と $b$ は、対応させる二つの概念である。どちらも、規格の概念か、ツールの概念（KiCad の接頭辞など）である。$\gamma$ は対応の根拠の種類（字面、意味、働き）、$\omega$ は関係の型、$\mathrm{src}$ は出典である。JIS と IEC の最新版の違い、81346-2 のクラスと KiCad の接頭辞の対応は、全て $M$ の行にする。

## 根拠の水準を上げる作業

規格 $s$ の本文を入手したら、$s$ を出典に有する規則と用語を本文と照らす。

```math
\mathrm{raise}(s):\ \forall q \in Q(s),\ \sigma_q := \text{要確認};\ \ \text{照らした後に}\ \ell(q) := \text{本文},\ \sigma_q := \text{承認（人間）}
```

照らした結果で $q$ が変われば、$q$ を $\tau(\delta)$ に有する成果物は P-4 で「要更新」になる。$\mathrm{raise}(s)$ は、管理 GUI で状態を有する作業として、規格の表に表示する。

## 和訳

規格の和訳の手順は [translation.md](translation.md) にある。

## コンテクストの組立て

ライター $a$ が成果物 $\delta$ を作成するとき、メインエージェントは、WASo-JP の $C_a$ の各段階に次のファイルを置く（[generalization.md](generalization.md)「コンテクストの組立て」）。

| 段階 | 内容 |
|---|---|
| 0 原則 | $Q(\delta)$ の規則の本文。水準と箇条を付ける |
| 1 方針 | $T\vert_\delta$、$V$、成果物の型 $g(\delta)$ のひな形 |
| 2 資料 | トレースでつながる上流の成果物、必要な部品の情報、前の回の指摘（箇所の単位） |
| 3 指示 | 作業の指示 |

## 人間の承認と表示

```math
H_{\mathrm{ap}} = \{\text{規則と } \theta_q \text{ の追加と変更},\ T \text{ と } V \text{ の版の更新},\ \text{製造のデータの出力}\}
```

管理 GUI は、$H_{\mathrm{ap}}$ の操作を承認の一覧に表示する。承認の画面では、根拠の箇条とプログラムの指摘を先に表示し、LLM の判定は人間が決定した後に開く（決定 12）。管理 GUI には次のビューを追加する。

| ビュー | 内容 |
|---|---|
| 規格 | $s$、版、JIS との対応、水準ごとの規則と用語の数、$\mathrm{raise}(s)$ の状態 |
| 規則 | $Q$ の一覧。$\ell$、$r$、$\sigma_q$ で絞り、承認する |
| 工程 | organize の工程のビューに、$\mu$ と注意の数を追加する |

エージェントとコンテクストの階層は、WASo-JP harness の図とビューで確認する。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-30 | 語彙を分野の標準の用語に修正した。この節を追加した |
