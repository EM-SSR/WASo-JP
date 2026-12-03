# パッケージ unitconv

このディレクトリーは、長さの単位を換算する Python のパッケージ unitconv である。成果物 SRC（ソースコード）に当たる。呼出し側とのインターフェースは ../docs/icd.qmd に、設計は ../docs/sdd.qmd にある。

このファイルで使う略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| SRC | 成果物の記号。ソースコードを指す（docs/waiso-auth/software/process.md の成果物の表） |
| CONVERSION、VALIDATION | コンポーネントの識別子。換算と、入力の検証を指す（../crit.qmd） |

各ファイルは、../crit.qmd が定める 2 個のコンポーネントのどちらか一つに属する。

| ファイル | 中身 | コンポーネント |
|---|---|---|
| \_\_init\_\_.py | パッケージを import したときに読むモジュール。関数 convert を公開する | CONVERSION |
| convert.py | 関数 convert。値を、ある単位から別の単位に換算する | CONVERSION |
| units.py | 単位の表。単位の記号から、1 単位をメートルで表した値への対応 | CONVERSION |
| validate.py | 関数 check_value と check_unit。換算の入力を検証する | VALIDATION |
