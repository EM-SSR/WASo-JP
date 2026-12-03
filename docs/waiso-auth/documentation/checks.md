# Docs の検査としきい値の定義

## 範囲

このファイルは、[formalization.md](formalization.md) の $K'_{\text{Docs}}$ の 10 個の検査と、$\Theta^{0}_{\text{Docs}}$ を規定する。検査ごとに、次のことを記載する。

- 入力から取り出す値
- 指摘の行の種類 kind
- 違反の式 $\psi_q$
- しきい値と出典

調査と決定のどちらにもない主張には、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization.md](formalization.md) | $R(y)$、$\mathrm{miss}$、$\mathrm{unresolved}$、$\mathrm{deliv}$ |
| [rule-candidates.md](rule-candidates.md) | 検査を使用する規則の候補 |
| [formalization/review.md](../formalization/review.md) | 判定の値、成果物が記載するしきい値、判定者と担当の独立 |
| [survey/docs-standards.md](../survey/docs-standards.md) | ツールの版とライセンス、LCB |

## 略語

| 略語 | 元の用語 |
|---|---|
| STE | ASD-STE100 Simplified Technical English |
| Directives | ISO/IEC 専門業務用指針 第 2 部（ISO/IEC Directives, Part 2） |
| RLV | ISO の Redline version。前の版との違いを示した版 |
| LCB | Language Confusion Benchmark。指定と違う言語が混ざる現象を測定するデータセット |
| LPR、WPR | Line-level Pass Rate、Word-level Pass Rate。行の単位と語の単位の合格率 |
| YAML | YAML Ain't Markup Language。qmd のヘッダーに使用するデータの形式 |
| URL | Uniform Resource Locator。ウェブの資源の所在 |

## 検査の一覧

$K'_{\text{Docs}}$ は、次の 10 個の検査から成る。検査の名前には、接頭辞 docs- を付ける。接頭辞がないと、Docs の検査 items と MG の検査 items の名前が重なるためである。どの検査も、[formalization/tree.md](../formalization/tree.md) の形 $K'_d(\mathit{name}) : (\mathit{path},\ \theta) \mapsto (\mathit{kind},\ \mathit{location},\ \mathit{value},\ \mathit{message})^{*}$ を有する。入力は qmd か markdown のファイルである。

| 検査 | 入力から取り出す値 | kind | 規則 |
|---|---|---|---|
| docs-items | YAML の欄、見出しの木 $H(\delta)$、番号付きの列 | missing-field、missing-section、empty-section | WI-1、2、6〜9 |
| docs-status | YAML の document_status、organize の行の $\sigma$ と $\hat\mu$ | status-unknown、status-mismatch | WI-37 |
| docs-placeholder | 地の文の語 | tbd、tbr | WI-12 |
| docs-numbering | 見出しの木 $H(\delta)$ | depth、single-child、hanging | WI-3〜5 |
| docs-sentence | 地の文の文 | length-ja、comma、kanji-run、noun-run、length-en、semicolon | WI-17、19、23、32 |
| docs-paragraph | 段落 | sentences | WI-30 |
| docs-link | リンクの参照先 | broken | WI-13 |
| docs-terms | 用語の書き方 | inconsistent | WI-33 |
| docs-language | 地の文の行 | line | WI-36 |
| docs-readability | 和文の読みやすさの記録 | readability | WI-38 |

## 地の文

地の文 $\mathrm{prose}(\delta)$ は、次のブロックの文字列である。

- 段落
- 列の項目
- 表のセル（docs-paragraph と docs-language の検査では除く。）

地の文から、次のものを除く。

- YAML のヘッダー
- コードのブロックと、行の中のコード
- 数式
- URL
- 引用のブロック

文は、「。」か、ブロックの終わりで区切る。段落は、空行で区切った地の文のブロックである。

## 判定の値

違反の行の集合は、[formalization/review.md](../formalization/review.md)「判定の値と所見」の $\mathit{out}_q(\delta)$ である。$\eta = P$ の規則の判定の値は、review.md の式で決定される。$\eta = L$ の規則では、検査の行は候補で、エディターが判定する。検査ごとの違反の式 $\psi_q$ は、次の表のとおりである。$\psi_q$ が真の行が、$\mathit{out}_q(\delta)$ に入る。

| 検査 | $\psi_q$ |
|---|---|
| docs-items | $r \in \mathrm{miss}(\delta)$ |
| docs-status | $\mathit{status}(\delta) \notin \mathcal{M}_\mu \ \lor\ \bigl(\sigma(\delta) = \text{承認} \land \mathit{status}(\delta) \ne \hat\mu(\delta)\bigr)$ |
| docs-placeholder | $(w, \ell) \in \mathrm{unresolved}(\delta)$ |
| docs-numbering | 下の $\psi_{\mathrm{num}}$ が偽になる見出し $h$ |
| docs-sentence | 文 $s$ の量が、$\theta_q$ のしきい値を超える。セミコロンでは、「;」か「；」が 1 個以上ある |
| docs-paragraph | 段落の文の数 $> 6$ |
| docs-link | 参照先のファイルか、ファイルの中のアンカーがない |
| docs-terms | 下の $\mathrm{cons}$ の式で、$\lvert J_\delta(t) \rvert \ge 2$ になる用語 $t$ |
| docs-language | $\ell \in \mathrm{cand}(\delta)$。この行は候補で、エディターが判定する（「Language Confusion」の節） |
| docs-readability | [formalization/review.md](../formalization/review.md)「しきい値と記録による判定」の式 |

## 見出しの構造

Directives の 22.3.2 は、細分箇条を 5 段までとし、1 個だけの細分箇条を禁じる。22.3.3 は、細分箇条の前に置く段落（hanging paragraph）を避けるとする。

```math
\psi_{\mathrm{num}}(h) \iff \mathrm{depth}(h) \le 5 \ \land\ \lvert \mathrm{ch}(h) \rvert \ne 1 \ \land\ \bigl(\mathrm{ch}(h) = \emptyset \lor \mathrm{hang}(h) = 0\bigr), \qquad
\mathrm{depth}(h) = \mathrm{level}(h) - \ell_0(\delta) + 1
```

- $\mathrm{level}(h)$ は、見出しの「#」の数である。
- $\ell_0(\delta)$ は、箇条の見出しの段である。題名を「#」で記載するドキュメントでは 2、YAML の title だけに記載するドキュメントでは 1 である。
- $\mathrm{ch}(h)$ は、$h$ の直下の見出しの集合である。
- $\mathrm{hang}(h)$ は、$h$ と最初の子の見出しの間にあるブロックの数である。

Directives の 22.3.2 の版の比較（RLV）は、段の例を 5.1.1.1.1.1 から 5.1.1.1.1 に修正した。この式は、修正した後の例に合わせ、箇条を 1 段目として扱う。

## 文の量

docs-sentence の検査は、文 $s$ ごとに、次の量を返す。和文の形態素は、textlint の preset-ja-technical-writing 12.1.0 が使用する形態素解析器 kuromoji で取る。

| kind | 量 | 和文か英文か |
|---|---|---|
| length-ja | $\lvert s \rvert$（文字の数） | 和文 |
| comma | 読点「、」の数 | 和文 |
| kanji-run | 続く漢字の数の最大 | 和文 |
| noun-run | 続く名詞の形態素の数の最大。数詞と接尾辞は計数しない | 和文 |
| length-en | STE の 8.5〜8.7 で計数した語の数 | 英文 |
| semicolon | 「;」と「；」の数 | 両方 |

英文は、$\mathrm{lid}(s) = \text{en}$ の文である。STE の 2.1 は、名詞の連なりを 3 語までとする。noun-run は、この規則を和文の名詞の形態素に適用した量である（仮説）。

## 用語の一貫性

STE の 1.11 は、同じ物に違う語を使用しないとする。9.4 は、用語と言い回しを一貫させるとする。$T$ は、waiso が有する用語のデータである。$T_\delta$ は、$T$ の見出し語のうち、$\delta$ に出る語の集合である。$J_\delta(t)$ は、$\delta$ で $t$ に該当する書き方の集合で、$T$ の英語の見出し語と、和訳の語を含む。

```math
\mathrm{cons}(\delta) = \frac{\lvert \{\, t \in T_\delta : \lvert J_\delta(t) \rvert = 1 \,\} \rvert}{\lvert T_\delta \rvert}, \qquad
\theta = 1
```

決定 60 は、ライターが ISO の英語の用語を基本は英語のまま記載すると規定する。ライターが用語を和訳してよいのは、ユーザーの言葉で「もし強く必要があれば」のときである。この検査は、どちらの書き方を選択しても、1 個のドキュメントの中で書き方を一つにすることを求める。用語の集合を選択する仕組みと、用語ごとの承認は作成しない。$T$ は、waiso が既に有する用語のデータである（[formalization/tree.md](../formalization/tree.md)「waiso が出すデータと規則の表の行」）。

## Language Confusion

docs-language の検査は、LCB が行ごとに行う判定を使用する（Marchisio ら 2024。[survey/docs-standards.md](../survey/docs-standards.md)「英語の用語と Language Confusion」）。LCB は、行の言語を fastText で判定し、全ての行が指定の言語である応答の割合を LPR とした。

```math
\mathrm{cand}(\delta) = \{\, \ell \in \mathrm{lines}(\mathrm{prose}(\delta)) : \mathrm{lid}(\ell) \ne \mathit{language\_code}(\delta) \,\}, \qquad
\mathit{out}_q(\delta) = \{\, \ell \in \mathrm{cand}(\delta) : \text{エディターが } \ell \text{ を違反と判定した} \,\}
```

$\mathrm{lid}$ は、fastText の言語判定のモデル lid.176 の最も確率の高い言語である（知識）。language_code は、YAML の欄で、ISO 7200 の 5.1.8 の言語コードである（WD-5、WD-9）。

この検査は、行を単位にするので、和文の行の中の英語の用語を違反にしない。LCB の語の単位の判定（WPR）は、用語集にない英単語を計数するので、用語集を作成しない決定 60 と合わない。そのため、語の単位の判定は使用しない。短い行では lid の誤りが増える（仮説）。そのため、規則 WI-36 の判定者は $\eta = L$ である。プログラムが候補の行を拾う。エディターが、候補を判定する（[formalization/review.md](../formalization/review.md)「判定者と担当の独立」）。

## しきい値

$\Theta^{0}_{\text{Docs}}$ は、出典のあるしきい値である。条件が付く値も $\Theta^{0}_{\text{Docs}}$ の既定の値にし、人間が承認した後に検査が使用する（決定 57）。

| 量 | 既定の値 | 条件 | 出典 |
|---|---|---|---|
| $\mathrm{depth}(h)$ | $\le 5$ | なし | Directives 22.3.2 |
| $\lvert \mathrm{ch}(h) \rvert$、$\mathrm{hang}(h)$ | $\ne 1$、$= 0$ | なし | Directives 22.3.2、22.3.3 |
| length-ja | $\le 100$ | なし | textlint の preset-ja-technical-writing 12.1.0 |
| comma | $\le 3$ | なし | 同上 |
| kanji-run | $\le 6$ | なし | 同上 |
| noun-run | $\le 3$ | なし | STE 2.1 |
| length-en | $\le 20$ | 文が手順の段にある | STE 5.1 |
| length-en | $\le 25$ | 文が手順の段の外にある | STE 6.3 |
| semicolon | $= 0$ | なし | STE 8.1 |
| 段落の文の数 | $\le 6$ | なし | STE 6.6 |
| $\lvert \mathrm{miss}(\delta) \rvert$、$\lvert \mathrm{unresolved}(\delta) \rvert$ | $= 0$ | なし | [formalization.md](formalization.md)「成果物の条件」 |
| broken | $= 0$ | なし | 24765 3.1909（include） |
| $\mathrm{cons}(\delta)$ | $= 1$ | なし | STE 1.11、9.4 |

手順の段は、$y(\delta) = \text{手順}$ のドキュメントの番号付きの列の項目である。

$\Theta^{\varnothing}_{\text{Docs}}$ は、和文の読みやすさ $X$ のしきい値だけである（[survey/docs-standards.md](../survey/docs-standards.md)「プログラムで測定できる量とツール」の Lee の式）。$X$ には、出典のしきい値がない。そのため、規則 WI-38 は $\theta_q.\mathtt{threshold} = \mathtt{artifact}$ を有し、成果物が評価の前にしきい値を記載する（決定 42、57）。$X$ は大きいほど易しいので、compare は >= にする（仮説）。記録は、jReadability の出力のファイルである。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
| 2026-11-28 | 規則の ID を、DOCS の群から WI の群に変えた |
| 2026-11-28 | 検査の名前に、接頭辞 docs- を付けた。MG の検査と名前が重ならないようにするためである。接頭辞の理由の文を修正した。表記のルールに従い、「からなる」を「から成る」にした |
