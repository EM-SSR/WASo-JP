# 通知を設定する画面のデザイントークン（tokens）

このディレクトリーには、通知を設定する画面のデザイントークンを置く。トークンは、World Wide Web Consortium（W3C）の Design Tokens Community Group（DTCG）が定めた [Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/) と [Color Module 2025.10](https://www.designtokens.org/tr/2025.10/color/) の形式で書く。

| ファイル | 成果物の記号 | 中身 |
|---|---|---|
| base.tokens.json | TOK | 色、間隔、大きさ、文字、動きのトークン |

## トークンを使う部品

一部のトークンの `$description` には、トークンの役割を書いた。この節の表に載せたトークンは、型が color のトークンと、size.target である。ほかのトークンを使う箇所は、スタイルシートで変数の名前を探すと分かる。表の部品の名前は、主に次の三つの決め方で付けた。

- 画面（[screens/notification-settings.html](../screens/notification-settings.html)）に表示する文字
- 部品の形
- 部品の働き

例えば、「戻る」と表示するボタンを、戻るボタンと呼ぶ。「音の種類」の欄は、音を選ぶ働きを持つので、音を選ぶ欄と呼ぶ。以下の表は、トークンごとに、使う部品と箇所を示す。

| トークン | 部品 | 箇所 |
|---|---|---|
| color.surface | 画面 | 地 |
| color.surface | ヘッダー | 地 |
| color.surface | 通知のアイコン | 地 |
| color.background | カード | 地 |
| color.background | 戻るボタン | 地 |
| color.background | 鳴らすボタン | 地 |
| color.background | オフのスイッチ | 地 |
| color.background | 音を選ぶ欄 | 地 |
| color.background | オンのスイッチ | つまみ |
| color.text.default | 見出し | 文字 |
| color.text.default | 項目の名前 | 文字 |
| color.text.default | 戻るボタン | 文字 |
| color.text.default | 音を選ぶ欄 | 文字 |
| color.text.muted | 項目を説明する文 | 文字 |
| color.text.on-primary | 保存するボタン | 文字 |
| color.primary | 保存するボタン | 地と枠線 |
| color.primary | オンのスイッチ | 地と枠線 |
| color.primary | 鳴らすボタン | 文字と枠線 |
| color.primary | フォーカスのある部品 | 輪郭線 |
| color.border | 戻るボタン | 枠線 |
| color.border | オフのスイッチ | 枠線とつまみ |
| color.border | 音を選ぶ欄 | 枠線 |
| color.icon | 通知のアイコン | 線 |
| color.icon | 音を選ぶ欄 | 山形の記号の線 |
| size.target | 戻るボタン | 高さと幅の最小値 |
| size.target | 音を選ぶ欄 | 高さの最小値 |
| size.target | 鳴らすボタン | 高さの最小値 |

## 検査が読む値

検査 contrast と color-difference が読む色の対は、`org.waiso` という項目に書いた。この項目は、色の対を持つトークンの `$extensions` の中にある。色差のしきい値は、ファイルの最上位に書いた。しきい値は次のとおりである。

| しきい値 | 値 | 意味 |
|---|---|---|
| deltaE00-distinct | 10 | 区別する 2 色の色差 $\Delta E_{00}$ の最小値 |
| deltaE00-match | 2 | 合わせる 2 色の色差 $\Delta E_{00}$ の最大値 |

検査の結果の記録（[chk-cdr.qmd](../chk-cdr.qmd)）は、この 2 個の値を、最初に記録したしきい値として持つ。値を変えるときは、人間の承認が必要である。この決まりは、docs/waiso-auth/design/checks.md の節「しきい値を書いた時期」にある。このパスは、WASo-JP のリポジトリーのルートからの相対パスである。

## スタイルシートの変数との対応

スタイルシート（[styles/settings.css](../styles/settings.css)）は、Cascading Style Sheets（CSS）の言語で書いた。スタイルシートの CSS の変数は、base.tokens.json のトークンと同じ値を持つ。変数の名前は、トークンの名前の「.」を「-」に換え、先頭に「--」を付けた名前である。例えば、color.text.default の変数は --color-text-default である。

型が fontWeight と typography の 5 個のトークンは、変数を持たない。スタイルシートでは、fontWeight の値を font-weight に、typography の lineHeight の値を line-height に、数で直接書いた。
