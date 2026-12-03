# 通知を設定する画面のウェブページ（screens）

このディレクトリーには、通知を設定する画面を、HyperText Markup Language（HTML）で書いたウェブページとして置く。px は、Cascading Style Sheets（CSS）の長さの単位（pixel）である。

| ファイル | 成果物の記号 | 識別番号 | 改訂の記号 | 中身 |
|---|---|---|---|---|
| notification-settings.html | SCR | NTF-SET-SCR | A | 通知を設定する画面の部品の並びと、操作の処理 |

画面は、次のファイルを読む。

- スタイルシート（[styles/settings.css](../styles/settings.css)）
- アイコン（[images/bell.svg](../images/bell.svg)）
- 通知の音（[sounds/notify.wav](../sounds/notify.wav)）

## 部品

画面は、上から順に次の部品を持つ。

1. ヘッダー：戻るボタン、題名「通知の設定」、通知のアイコン
2. カード「通知を受け取る」：通知の種類ごとのスイッチ 3 個
3. カード「通知の音」：音を選ぶ欄と、鳴らすボタン
4. 保存するボタン

スイッチの button 要素は、属性 role="switch" と属性 aria-checked を持つ。スイッチを押すと、aria-checked の値が変わる。鳴らすボタンを押したとき、音を選ぶ欄の値が「チャイム」なら、画面は audio 要素を再生する。

## 検査

画面の検査は、幅 390 CSS px、高さ 844 CSS px のビューポートで行う。この大きさは、評価の報告書（[evr.qmd](../evr.qmd)）の欄 screens に書いた。結果は、[chk-cdr.qmd](../chk-cdr.qmd) にある。
