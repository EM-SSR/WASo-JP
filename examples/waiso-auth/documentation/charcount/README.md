# コマンド charcount

このディレクトリーは、コマンド `charcount` を有する。Docs の例は、このコマンドの取扱説明書を作成する。使い方は、取扱説明書 `../docs/usrd.qmd` にある。

UTF-8 は、Unicode の文字を 1〜4 バイトで表す符号化の方式（Unicode Transformation Format, 8-bit）である。`charcount` は、UTF-8 のテキストファイルの行数と文字数を、ファイルごとに出力する。

| パス | 内容 |
|---|---|
| `charcount.py` | `charcount` の本体。Python の標準のライブラリーのほかに、パッケージを使用しない |
| `test_charcount.py` | 取扱説明書の例と終了の状態を、実際の動作と比較する試験。試験の名前の末尾の番号は、要求仕様 `../docs/syrs.qmd` の要求の識別子である |
| `samples/` | 試験と取扱説明書の例が入力にするファイル（`samples/README.md`） |

試験のコマンドは、次のとおりである。このコマンドは、このディレクトリーで実行する。

```
python -m unittest -v test_charcount
```
