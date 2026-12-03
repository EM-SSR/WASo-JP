# 通知を設定する画面の画像（images）

このディレクトリーには、通知を設定する画面のベクター画像（Scalable Vector Graphics、SVG）と、ラスター画像（Portable Network Graphics、PNG）を置く。px は、Cascading Style Sheets（CSS）の長さの単位（pixel）である。

| ファイル | 成果物の記号 | 識別番号 | 改訂の記号 | 中身 |
|---|---|---|---|---|
| bell.svg | VEC | NTF-SET-VEC | A | ヘッダーに置く通知のアイコン。幅と高さは 24 CSS px |
| notification-settings.png | IMG | NTF-SET-IMG | A | 画面を幅 390 画素、高さ 844 画素で描画した画像 |

## 通知のアイコン（bell.svg）

アイコンの図形は、g 要素にまとめた。g 要素は、属性 role="img" と、子の title 要素を持つ。検査は、この g 要素を非テキストの図形として読み、g 要素の下にある rect 要素の色を、背景の色にする。rect 要素の色は、ヘッダーの地の色 color.surface である。

## 画面の画像（notification-settings.png）

PNG は、画面（[screens/notification-settings.html](../screens/notification-settings.html)）を Playwright の Chromium で描画して作った。そのため、PNG の内容は、画面とスタイルシートで決まる。描画の手順は、[scripts/README.md](../scripts/README.md) にある。画面かスタイルシートを変えたときは、PNG を作り直す。

PNG の文字と図形の場所は、評価の報告書（[evr.qmd](../evr.qmd)）の欄 regions に書いた。検査 contrast は、この欄の 5 個の領域から色の対を作る。
