# unitconv の試験

このディレクトリーには、パッケージ unitconv の試験を pytest で書いて置いている。試験は、WAISO-Auth が Python 用に持つ言語のアダプターが実行する。実行の手順は、../out/README.md の「ファイルを作り直す手順」にある。

このファイルで使う略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| JUnit XML | 試験の結果の共通の形式（docs/waiso-auth/software/languages.md） |
| UT、VT | 試験ケースの ID の接頭辞。単体と結合の試験（../docs/tstp.qmd）と、妥当性確認の試験（../docs/svs.qmd）を指す |
| CONVERSION、VALIDATION | コンポーネントの識別子。換算と、入力の検証を指す（../crit.qmd） |

このディレクトリーのファイルは、次のとおりである。

| ファイル | 中身 |
|---|---|
| test_validate.py | VALIDATION の単体試験 UT-1〜UT-6 |
| test_convert.py | CONVERSION の単体試験 UT-7、UT-8、結合試験 UT-9、妥当性確認の試験 VT-1〜VT-4 |

試験の関数の名前は、test_ と、試験ケースの ID からハイフンを除いて小文字にした文字列で始まる。例えば、UT-1 の試験の関数の名前は、test_ut1_ で始まる。試験の報告（../docs/tstr.qmd）は、この名前で、JUnit XML の結果と試験ケースを対応させる。
