# 通知を設定する画面のスタイルシート（styles）

このディレクトリーには、通知を設定する画面のスタイルシートを置く。スタイルシートは、Cascading Style Sheets（CSS）の言語で書いた。

| ファイル | 成果物の記号 | 識別番号 | 改訂の記号 | 中身 |
|---|---|---|---|---|
| settings.css | STY | NTF-SET-STY | A | 画面の色、大きさ、部品の見た目 |

settings.css には、日本語のコメントを書かなかった。WASo-JP の強いルールの検査は、CSS のファイルを文章として読む。日本語のコメントを書くと、検査は、コメントを含む段落の終わりの「}」に句点がないことを指摘する。そのため、識別番号と値の決め方は、この README.md に書いた。

## 値の決め方

- 色と大きさの値は、トークン（[tokens/base.tokens.json](../tokens/base.tokens.json)）の値と同じである。CSS の変数の名前は、トークンの名前の「.」を「-」に換え、先頭に「--」を付けて作る。
- 操作の部品は、appearance を none にし、枠線を描く。検査は、ブラウザーの既定の外観を持つ部品の、非テキストのコントラスト比を判定できないからである。
- 音を選ぶ欄の右端にある山形の記号は、select 要素を囲む span 要素（クラス select-wrap）の疑似要素で描く。山形を select 要素の背景の画像にすると、検査が文字の背景の色を決められないからである。

## 検査

スタイルシートの検査は、このスタイルシートを読む画面（[screens/notification-settings.html](../screens/notification-settings.html)）を開いて行う。結果は、[chk-cdr.qmd](../chk-cdr.qmd) にある。
