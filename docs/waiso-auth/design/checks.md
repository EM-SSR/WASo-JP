# プロファイル Design の検査

## 範囲

このファイルは、$K'_{\text{Design}}$ の 8 個の検査を規定する。検査ごとに、次のことを記載する。

- 入力の形式と、取り出す値
- 式
- しきい値と出典
- 指摘の形

調査と決定のどちらにもない主張には、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization.md](formalization.md) | 記号、検査の一覧、判定者 |
| [formalization/tree.md](../formalization/tree.md)、[formalization/review.md](../formalization/review.md) | 検査の行の形と、判定の値の式 |
| [design-standards](../survey/design-standards.md) | 式としきい値の調査 |
| [profiles/generalization.md](../profiles/generalization.md) | 出典にしきい値がない量の扱い |
| [process.md](process.md) | 検査の結果の記録（CHK）の行 |
| [headers.md](headers.md) | 評価の報告書と検査の結果の記録の YAML の欄 |

## 略語

| 略語 | 元の用語 |
|---|---|
| CIE | 国際照明委員会（Commission internationale de l'éclairage） |
| LFE | 低い周波数の効果音のチャンネル（Low-Frequency Effects） |
| UI | ユーザーインターフェース（User Interface） |
| sRGB | IEC 61966-2-1 が規定する標準の RGB の色空間（standard Red Green Blue） |
| CIELAB | CIE が規定する L\*a\*b\* の色空間 |
| SHA-256 | ハッシュ関数の一つ（Secure Hash Algorithm 2 の 256 ビット版） |

ほかの略語は、formalization.md の「略語」の表にある。

## ツール

検査は、次のツールを使用する。版は、2026-11-24 に PyPI と npm で確認した最新の版である。版を変えるときは、この表を修正する。

| ツール | 版 | ライセンス | 使用する検査 |
|---|---|---|---|
| Playwright for Python（Chromium を含む） | 1.65.2 | Apache-2.0 | contrast、spacing、target |
| axe-core | 4.14.1 | MPL-2.0 | contrast、spacing、target |
| colour-science | 0.4.7 | BSD-3-Clause | contrast、color-difference |
| Pillow | 13.0.0 | MIT-CMU | contrast（PNG） |
| soundfile | 0.14.0 | BSD-3-Clause | loudness、true-peak |
| pyebur128（libebur128 の Python 用ライブラリー） | 0.1.1 | MIT | loudness、true-peak |

tokens-syntax と report-items は、ハーネスの Python で JSON と YAML を参照する。

## 指摘の形と判定の値

この節の内容は、[checks-findings.md](checks-findings.md) にある。

## 検査が参照する評価の報告書

contrast、spacing、target は、評価の報告書の YAML の欄を参照する。$R(\delta)$ は、[headers.md](headers.md)「qmd の探し方」で検出した評価の報告書のうち、欄 targets に $\delta$ のパスを有するものである。$R(\delta)$ が 2 個以上あるときは、欄を参照しない。欄を読めないときの扱いは、次のとおりである。

- contrast：PNG の色の対を作らず、no-regions の行を返す
- spacing と target：欄 screens がないものとして、既定のビューポートで開く

## contrast：コントラスト比

### 式としきい値

WCAG 2.2 の相対輝度とコントラスト比を使用する（design-standards「コントラスト比、文字の間隔、的の大きさ」）。$c_{\mathrm{sRGB}}$ は、sRGB の成分 $c \in \{R, G, B\}$ を 0〜1 にした値である。

```math
c = \begin{cases} c_{\mathrm{sRGB}} / 12.92 & c_{\mathrm{sRGB}} \le 0.04045 \\ \bigl((c_{\mathrm{sRGB}} + 0.055)/1.055\bigr)^{2.4} & \text{それ以外} \end{cases}, \qquad
L = 0.2126 R + 0.7152 G + 0.0722 B, \qquad
\kappa(f, b) = \frac{\max(L_f, L_b) + 0.05}{\min(L_f, L_b) + 0.05}
```

色の対は $p = (f,\ b,\ u)$ である。$f$ は前景の色、$b$ は背景の色、$u \in \{\text{text},\ \text{large-text},\ \text{non-text}\}$ は用途である。3 個の規則は、同じ検査を違う $\theta$ で呼ぶ。$\kappa$ は丸めない。

| 規則 | 用途としきい値 $\theta_\kappa(u)$ | 出典 |
|---|---|---|
| contrast-aa | text は 4.5、large-text は 3 | WCAG 2.2 の 1.4.3 |
| contrast-aaa | text は 7、large-text は 4.5 | WCAG 2.2 の 1.4.6 |
| contrast-nontext | non-text は 3 | WCAG 2.2 の 1.4.11 |

```math
\psi_\kappa = \exists p \in P(\delta) :\ u(p) \in \mathrm{dom}\,\theta_\kappa \ \land\ \kappa(p) < \theta_\kappa(u(p))
```

大きな文字は、24 CSS px 以上か、18.67 CSS px（14 ポイント）以上で太さが 700 以上の文字である。この値は、axe-core が使用する値である。WCAG 2.2 は、日本語の大きな文字の目安を、日本語の拡大文字の大きさで決定するとしている。日本語の値を確認するまで、同じ値を使用する（仮説）。

$f$ の不透明度 $\alpha_f$ が 1 より小さいときは、sRGB の値で $f' = \alpha_f f + (1 - \alpha_f) b$ を計算し、$f'$ を前景の色にする。これは、axe-core と同じ計算である（仮説）。

### 形式ごとの色の対 $P(\delta)$

| 型 | $P(\delta)$ の取り出し方 |
|---|---|
| トークン | 型が color のトークン $t$ の $extensions にある、"org.waiso" の項目 contrast を読む。contrast の各項 $\{\text{against}: a,\ \text{use}: u\}$ から、$(t,\ a,\ u)$ を作る。$a$ は、型が color のトークンへの参照である。色は、colour-science で CIE XYZ（D65）に変換し、$L = Y$ にする。colorSpace が srgb のとき、$Y$ は上の式の $L$ と同じ値である |
| 画面 | Chromium で HTML を開き、load のイベントの後に axe-core の規則 color-contrast と color-contrast-enhanced を実行する。非テキストの対は、下の「画面の非テキストの対」で作成する |
| スタイルシート | link 要素の rel が stylesheet で、href が $\delta$ を指す画面を全て検査する。その画面の行を、$\delta$ の行にする。画面は、$R(\delta)$ の報告書のディレクトリーの下から探す。$R(\delta)$ を読めないときは、$\delta$ の親の親のディレクトリーの下から探す |
| ベクター画像 | Chromium で SVG を開く。text 要素 $e$ ごとに、$f$ は $e$ の計算した fill である。$b$ は、次の手順で決定する。<br>1. $e$ のバウンディングボックスの中心で、document.elementsFromPoint を呼ぶ<br>2. 返った要素から、$e$ とその子孫を除く<br>3. 残った要素のうち、最初の図形の fill を $b$ にする<br>$e$ の大きさは、計算した font-size に、getScreenCTM の拡大率を掛けた値である |
| ラスター画像 | $R(\delta)$ の欄 regions が、領域 $\rho = (\mathit{id},\ [x, y, w, h],\ u,\ f)$ を列挙する。欄の形は、下の「PNG の領域の欄」にある。$f$ は "#rrggbb" の前景の色である。$b$ は、領域の内側に沿った幅 1 画素の縁の画素のうち、最も多い画素値である。最頻値が複数あるときは、16 進の文字列で最小の値にする。画素値は sRGB とする |

ベクター画像の非テキストの対は、次のどちらかを満たす要素から作成する（仮説）。

- 属性 role が img、graphics-symbol、graphics-object のどれかである
- 子に title 要素を有する

$f$ は、stroke が none でなく stroke-width が正なら stroke、それ以外なら fill である。$b$ は、text 要素と同じ方法で決定する。SVG の大きさは、width と height の属性の CSS px である。属性がないときは、viewBox の幅と高さを CSS px とする（仮説）。

### 画面の非テキストの対

axe-core は、1.4.11 の規則を有しない（design-standards の表）。ハーネスは、Chromium で次の要素 $e$ を集める。

- 要素が button、select、textarea、type が hidden でない input のどれかである
- 属性 role が button、checkbox、radio、switch、slider、tab、textbox、combobox のどれかである

disabled の要素と、aria-disabled が true の要素は除く。バウンディングボックスの幅か高さが 0 の要素も除く。$f$ は、次の順で決定する。

1. border-top-width が正で、border-top-style が none でも hidden でもないとき、$f$ は border-top-color である。
2. 1 に当たらず、background-color の不透明度が正のとき、$f$ は background-color である。
3. 1 と 2 のどちらにも当たらない要素では、ハーネスは対を作成しない。この要素は、文字で識別する要素である。

$b$ は、$e$ の親から順に先祖をたどって決定する。background-color の不透明度が 1 の要素に初めて当たったとき、その background-color を $b$ にする。

### ビューポート

画面とスタイルシートの検査は、$R(\delta)$ の欄 screens の各項 $\{\text{path},\ \text{viewport}: [w, h]\}$ の大きさで開く。項がないときは、Playwright の既定の 1,280 × 720 で開く。

### 指摘

| kind | 区分 | location | value | message |
|---|---|---|---|---|
| contrast | 違反 | トークンの名前の列（例：color.text.default）、画面のパスと axe-core の target の CSS セレクターとビューポート、SVG の要素の XPath、PNG の領域の id | $\kappa$、$f$、$b$、$u$ | {location} のコントラスト比 {κ} が {θ} を下回る |
| needs-review | 人の確認 | 同上 | axe-core の messageKey 又は理由 | {location} の背景の色を決定できない |
| no-pairs | 情報不足 | ファイルのパス | 型が color のトークンの数 | 色の対がない |
| translucent-background | 情報不足 | 同上 | $b$ の不透明度 | 背景の色が半透明である |
| no-background | 情報不足 | SVG の要素の XPath | なし | 要素の下に背景の図形がない |
| no-page | 情報不足 | CSS のパス | なし | このスタイルシートを参照する画面がない |
| no-regions | 情報不足 | PNG のパス | 欄を参照した報告書の数（0 か 1） | 領域を記載した評価の報告書がない |
| foreground-not-found | 人の確認 | PNG の領域の id | $f$ | 前景の色の画素が領域にない |
| transparent | 情報不足 | PNG の領域の id | 不透明度が 255 でない画素の数 | 領域に透明な画素がある |

needs-review になるのは、axe-core の incomplete の行と、次の 3 個の場合である。

- SVG の fill が url(...) のグラデーションかパターンである
- 図形の下にある要素が image 要素である
- 画面の非テキストの要素で、計算した appearance が none でない。この要素は、ブラウザーの既定の外観を有することがある（1.4.11 の例外）。Chromium の button の既定の appearance は auto なので、CSS で appearance を none にしていないボタンは、全て人の確認になる。

## spacing：文字の間隔

WCAG 2.2 の 1.4.12 は、次の大きさまで文字の間隔を広げても、内容と機能が失われないことを求める。倍率は、文字の大きさに対する値である。

- 行の高さ：1.5 倍
- 段落の後の間隔：2 倍
- 字間：0.12 倍
- 語間：0.16 倍

ハーネスは、Chromium で画面を開き、次のスタイルを追加する前と後で、内容が切れた要素の集合 $O_0$、$O_1$ を求める。

```css
* { line-height: 1.5 !important; letter-spacing: 0.12em !important; word-spacing: 0.16em !important; }
p { margin-bottom: 2em !important; }
```

```math
\mathrm{cut}(e) \iff \mathrm{overflow}(e) \in \{\texttt{hidden},\ \texttt{clip}\} \ \land\ \bigl(\mathrm{scrollWidth}(e) > \mathrm{clientWidth}(e) \lor \mathrm{scrollHeight}(e) > \mathrm{clientHeight}(e)\bigr)
```

```math
\psi_{\text{spacing}} = (O_1 \setminus O_0 \ne \emptyset) \ \lor\ \mathit{out}_{\text{avoid-inline-spacing}} \ne \emptyset
```

$\mathrm{overflow}(e)$ は、overflow-x か overflow-y の計算した値である。$O_k$ は、$\mathrm{cut}(e)$ が真で、文字を含む要素の集合である。この式は、切れる内容を検出するが、重なる文字は検出しない（仮説）。axe-core の規則 avoid-inline-spacing は、style 属性で文字の間隔を !important に固めた要素を返す。

### 指摘

| kind | 区分 | location | value | message |
|---|---|---|---|---|
| clipped | 違反 | 画面のパス、CSS セレクター、ビューポート | scrollWidth、clientWidth、scrollHeight、clientHeight | {location} の内容が、文字の間隔を広げると切れる |
| inline-spacing | 違反 | 同上 | style 属性の値 | {location} の文字の間隔が style 属性で固定されている |
| needs-review | 人の確認 | 同上 | axe-core の messageKey | {location} を人が確認する |

## target：ポインターの的の大きさ

axe-core の規則 target-size で検査する。しきい値は 24 × 24 CSS px である（WCAG 2.2 の 2.5.8）。axe-core は、的の間隔の例外を計算する。

### 指摘

| kind | 区分 | location | value | message |
|---|---|---|---|---|
| target-size | 違反 | 画面のパス、CSS セレクター、ビューポート | 的の幅と高さ、近くの的との間隔 | {location} の的が 24 CSS px より小さい |
| needs-review | 人の確認 | 同上 | axe-core の messageKey | {location} の的の大きさを人が確認する |

## color-difference：色差 CIEDE2000

トークンの色の対の色差を、CIEDE2000 で計算する（ISO/CIE 11664-6:2022）。出典にしきい値がないので、成果物がしきい値を記載する（決定 42）。

### 取り出す値

型が color のトークン $t$ の $extensions にある、"org.waiso" の項目から、2 種類の対を作成する。

- distinct の各項 $\{\text{from}: a\}$：区別する対 $(t, a)$
- match の各項 $\{\text{to}: a\}$：合わせる対 $(t, a)$

しきい値は、deltaE00-distinct と deltaE00-match の値である。2 個の値は、ファイルの最上位の $extensions にある、"org.waiso" の項目 thresholds に書く。色は、colour-science で CIE XYZ（D65）に変換し、白色点を D65 とした CIELAB に変換する（仮説）。色差は colour-science の delta_E で、method を "CIE 2000"、$k_L = k_C = k_H = 1$ にして計算する。式は Sharma ら（2005）の式（1）〜（21）である（design-standards「色差：CIEDE2000」）。

### 式としきい値

```math
\psi_{\Delta E_{00}} = \bigl(\exists (t, a) \in P_{\mathrm{dist}} :\ \Delta E_{00}(t, a) < \theta_{\mathrm{dist}}\bigr) \ \lor\ \bigl(\exists (t, a) \in P_{\mathrm{match}} :\ \Delta E_{00}(t, a) > \theta_{\mathrm{match}}\bigr)
```

### しきい値を記載した時期

[profiles/generalization.md](../profiles/generalization.md)「出典にしきい値がない量」の $t_\theta(\delta) \le t_{\mathrm{eval}}(\delta)$ を、次のように決定する。検査の結果の記録（CHK）の欄と、$\theta^{(0)}_c(\delta)$ と $A_c(\delta)$ の式は、[headers.md](headers.md)「検査の結果の記録の欄」にある。$\theta$ は、トークンのファイルに今書いてあるしきい値である。$c$ を color-difference として、次の式が真のとき違反とする。

```math
\theta^{(0)}_c(\delta) \text{ がある} \ \land\ \theta \ne \theta^{(0)}_c(\delta) \ \land\ \theta \notin A_c(\delta)
```

提供の繰り返しの途中でも、ライターはしきい値を変えられない。

### 指摘

| kind | 区分 | location | value | message |
|---|---|---|---|---|
| too-close | 違反 | 2 個のトークンの名前 | $\Delta E_{00}$、$\theta_{\mathrm{dist}}$ | {location} の色差 {ΔE} が {θ} より小さい |
| too-far | 違反 | 同上 | $\Delta E_{00}$、$\theta_{\mathrm{match}}$ | {location} の色差 {ΔE} が {θ} より大きい |
| threshold-changed | 違反 | ファイルのパス | $\theta$、$\theta^{(0)}$ | しきい値が最初の記録から変わった |
| no-threshold | 情報不足 | 同上 | 対の数 | 対があるのに、しきい値がない |
| translucent | 情報不足 | トークンの名前 | 不透明度 | 半透明の色の色差は計算しない |

## loudness と true-peak：ラウドネスとピーク

### 取り出す値

soundfile で WAV を参照し、標本を浮動小数点数にする。チャンネルの数 $n$ と、pyebur128 に設定するチャンネルの種類は、次のとおりである。

| $n$ | チャンネルの種類 | 重み $G_i$ |
|---|---|---|
| 1 | 左 | 1.0 |
| 2 | 左、右 | 1.0、1.0 |
| 6 | 左、右、中央、LFE、左サラウンド、右サラウンド。WAVE_FORMAT_EXTENSIBLE のチャンネルマスクが 0x3F のときに限る | 1.0、1.0、1.0、使用しない、1.41、1.41 |

ほかの $n$ では、情報不足にする。pyebur128 は、BS.1770 の K 特性の重みとゲートで、統合したラウドネス $L_{KG}$ を計算する（design-standards「ラウドネスと true-peak」）。BS.1770-5 は、-4 の式を、チャンネルの数が多い音響のシステムに広げた版である。1、2、6 チャンネルの式は、-4 と同じである（仮説）。

### 式としきい値

```math
\psi_{L_{KG}} = \lvert L_{KG} + 23.0 \rvert > 1.0, \qquad
\psi_{\text{TP}} = \max_i \mathrm{TP}_i > -1.0\ \text{dBTP}
```

$\mathrm{TP}_i$ は、チャンネル $i$ の true-peak のレベルである。しきい値は EBU R 128 の h）と m）の値である。R 128 の測定の誤差（±0.2 LU、±0.3 dB）は、しきい値に追加しない。R 128 の目標は放送の番組の値である。この値を UI の報知音にも適用する（仮説）。

### 指摘

| kind | 区分 | location | value | message |
|---|---|---|---|---|
| loudness | 違反 | WAV のパス | $L_{KG}$（LUFS） | ラウドネス {L} LUFS が −23.0 ± 1.0 の外にある |
| true-peak | 違反 | WAV のパスとチャンネルの番号 | $\mathrm{TP}_i$（dBTP） | true-peak {TP} dBTP が −1 dBTP を超える |
| channels | 情報不足 | WAV のパス | $n$、チャンネルマスク | チャンネルの配置を決定できない |
| too-short | 情報不足 | 同上 | 長さ（秒） | 400 ms のブロックが 1 個もない |
| silent | 情報不足 | 同上 | なし | 全てのブロックがゲートで除かれた |

## tokens-syntax：トークンの構文

ハーネスの Python で JSON を参照し、DTCG の Format Module 2025.10 と Color Module 2025.10 の規則を検査する（design-standards「成果物の形と検査」）。$value を有する JSON のオブジェクトをトークン、ほかのオブジェクトをグループとする。トークンの型は、次の順で探して、最初に見付かった値である。

1. トークンの $type
2. 先祖のグループの $type
3. 参照先のトークンの型

### 指摘

| kind | 区分 | 条件 | message |
|---|---|---|---|
| json | 違反 | JSON として読めない | JSON として読めない |
| name | 違反 | トークンかグループの名前が $ を先頭に有するか、{、}、. を含む | 名前 {location} に使えない文字がある |
| type | 違反 | 型が 13 個の型（color、dimension、fontFamily、fontWeight、duration、cubicBezier、number、strokeStyle、border、transition、shadow、gradient、typography）にない | 型 {value} は DTCG の型にない |
| type-unresolved | 違反 | 型を決定できない | {location} の型を決定できない |
| reference | 違反 | 参照（{a.b} か $ref）の先がないか、参照が循環する | {location} の参照 {value} を解決できない |
| color | 違反 | colorSpace が 14 個の値にないか、components の要素が 3 個でないか、alpha が 0〜1 の外にある | {location} の色の値が形式に反する |
| unit | 違反 | dimension の unit が px と rem のどちらでもないか、duration の unit が ms と s のどちらでもない | {location} の単位 {value} は使えない |

location は、トークンかグループの名前の列である。value は、条件に当たった値である。colorSpace の 14 個の値は、srgb、srgb-linear、hsl、hwb、lab、lch、oklab、oklch、display-p3、a98-rgb、prophoto-rgb、rec2020、xyz-d65、xyz-d50 である。

## report-items：評価の報告書の欄

評価の報告書の YAML のヘッダーに、必須の欄が全てあるかを検査する。欄の一覧は、[headers.md](headers.md)「評価の報告書の欄」にある。欄 targets の各項では、記載した SHA-256 と、今のファイルの SHA-256 を比べる。

### 指摘

| kind | 区分 | location | value | message |
|---|---|---|---|---|
| missing-field | 違反 | 欄の名前 | なし | 欄 {location} がない |
| stale-target | 違反 | targets の項のパス | 記載した SHA-256 と、ファイルの SHA-256 | {location} が評価の後に変わった |
| missing-target | 違反 | 同上 | なし | {location} のファイルがない |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-24 | 最初の版 |
| 2026-11-25 | 評価の報告書の欄を headers.md に移した。評価の報告書と検査の結果の記録の探し方、しきい値の変更の式、appearance が auto のボタンの扱いを記載した |
| 2026-11-30 | 構造の規則 F-1 の字数の最大値を超えたので、節「指摘の形と判定の値」を [checks-findings.md](checks-findings.md) に分割した。語彙を分野の標準の用語に修正した |
