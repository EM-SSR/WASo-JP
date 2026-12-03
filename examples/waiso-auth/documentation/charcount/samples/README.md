# charcount の入力の例

このディレクトリーは、`../test_charcount.py` と取扱説明書 `../../docs/usrd.qmd` の例が入力にするファイルを有する。LF は、改行の制御文字（Line Feed）である。UTF-8 は、Unicode の文字を 1〜4 バイトで表す符号化の方式（Unicode Transformation Format, 8-bit）である。

| ファイル | 内容 |
|---|---|
| `greeting.txt` | 「こんにちは」と「世界」の 2 行のテキスト。改行は LF で、行数は 2、文字数は 9 である |
| `broken.txt` | 値 0xFF のバイトと値 0xFE のバイトの 2 バイトから成るファイル。UTF-8 では読み込めないファイルの例である |

`missing.txt` は、ないファイルの例として試験が指定する名前で、このディレクトリーには置かない。
