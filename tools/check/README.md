# 検査のスクリプト

## 範囲

このディレクトリーには、和訳と書き起こしを検査するスクリプトと、WAISO の規則の表を確認するスクリプトを置いている。どれもリポジトリーのルートで実行する。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [docs/translation/standard/bootstrap.md](../../docs/translation/standard/bootstrap.md)、[review.md](../../docs/translation/standard/review.md)、[formalization.md](../../docs/translation/standard/formalization.md)、[glossary.md](../../docs/translation/standard/glossary.md) | 和訳と書き起こしの検査の手順と式 |
| [bootstrap-docs-management-math.md](../../docs/waiso-auth/profiles/bootstrap-docs-management-math.md) | 規則の表の版 1 の合格基準 |

## スクリプトの一覧

| スクリプト | 役割 | 手順の出典 |
|---|---|---|
| transcription.py | Official-Docs-JP と公用文の PDF のテキストを、ページごとに比べる | docs/translation/standard/bootstrap.md の「フェーズ 0 の確認」 |
| lint.py | 訳文に textlint と文字の検索をかけ、公用文のルール ID を付けて出す | docs/translation/standard/review.md の「lint」 |
| structure.py | 原文と訳文の段落、箇条、例文の数を比べる | docs/translation/standard/formalization.md の検査項目「形が同じ」 |
| terms.py | 用語集の訳語が訳文に入っているかを調査する | docs/translation/standard/glossary.md の最後の式 |
| rules_management.py | MG の規則の表（docs/waiso/rules/management/ の .md）の列、理由、型の制約、原文のユニットを確認する | docs/waiso-auth/profiles/bootstrap-docs-management-math.md のフェーズ 5 の合格基準 |
| rules_docs.py | Docs の規則の表（docs/waiso/rules/docs/）の列、理由、型の制約、検査、原文のユニットを確認する | 同上 |
| rules_math.py | Math の規則の表（docs/waiso/rules/math/）の列、理由、型の制約、検査、原文のユニットを確認する | 同上 |

各スクリプトは、問題がなければ終了コード 0 を、差分や指摘があれば 1 を返す。rules_management.py と rules_docs.py を除くスクリプトは、`--json` を付けると、結果を JSON で出す。

## 必要なもの

- Python 3.12 以降
- PyMuPDF（transcription.py が使う。`pip install pymupdf`）
- Node.js と npx（lint.py が textlint を呼ぶ）

## transcription.py

```
python tools/check/transcription.py
python tools/check/transcription.py --json
```

docs/md-ref/Official-Docs-JP/ の markdown を tools/check/official-docs-order.txt の順に連結し、`<!-- p. n -->` の印でページに分割する。印のないファイルの先頭は、前のページの続きとして扱う。Official-Docs-JP/README.md と `ルールID.md` は書き起こしの外なので、一覧に入れていない。

PDF は docs/pdf/ から、名前に「公用文作成の考え方」を含むファイルを探して使う。別のファイルを使うときは `--pdf` で指定する。各ページのテキストは PyMuPDF で取り、次の行を除く。

- 下端（y > 780pt）のページ番号。「`(３)`」「- 12 -」「<4>」「i」「ii」の形の行
- 上端（y < 40pt）の柱。「＞」を含む行と、「公用文作成の考え方」「目次」「解説の見方」「関係資料一覧」「索引」の行

上端か下端にあっても、この形に合わない行は本文に保持する。その行は「注意」として出力に出る。

比べる前に、両方のテキストを次のように正規化する。

- PDF：全ての空白と改行を除く。
- markdown：HTML コメント、見出しの `#`、行頭の `- ` と `>`、表の `|` と区切りの行、太字の `**`、`\` のエスケープを除く。リンクは文字を保持する。HTML タグ（`<ruby>`、`<rt>`、`<u>`、`<b>`、`<br>`、`<table>` など）はタグを除き、中の文字を保持する。最後に全ての空白と改行を除く。

出力の読み方は、次のとおりである。

```
ページ数: 63
一致: 56
差分あり: 7

== p. 22（PDF 1081 字、markdown 1081 字、並び順の違いのみ、差分 6 箇所）
  [insert] …華な、ぜいたくな誤謬×→誤り塵【PDF:｜MD:×】埃××→ほこり脆×弱な→弱い、…
```

- 「並び順の違いのみ」は、そのページの文字の多重集合が PDF と markdown で同じことを表す。表や縦書きの例で、抽出したテキストの位置がずれたときに出る。「文字の過不足あり」は、どちらかにない文字がある。
- 差分の各行は difflib の差分で、`[replace]` `[delete]` `[insert]` のどれかが付く。`【PDF:…｜MD:…】` の左が PDF の文字、右が markdown の文字で、前後の 15 字は PDF 側のテキストである。

差分が出たページは、PDF の画像と 1 件ずつ照らして確認する（bootstrap.md）。

## lint.py

```
python tools/check/lint.py .work/ja/W3C-COGA-JP/design-guide/objective-3/use-clear-words.md
python tools/check/lint.py --json {訳文} {訳文} ...
```

引数の markdown ファイルに、次の検査をかける。出力の各行の形は、`ファイル:行:列: [ルール ID] 検査名: メッセージ` である。最後の行は、件数である。

| ルール ID | 検査名 | 内容 |
|---|---|---|
| Ⅲ-3-コ | no-double-negative-ja | 二重否定 |
| Ⅲ-3-キ | no-doubled-joshi | 一文の中の同じ助詞の連続 |
| Ⅱ-5-ウ-(イ) | ja-no-redundant-expression | 「することができる」などの冗長な表現 |
| Ⅰ-1 | ja-hiragana-keishikimeishi、ja-hiragana-fukushi、ja-hiragana-hojodoushi | 仮名で書く形式名詞、副詞、補助動詞 |
| Ⅰ-1 | joyo-kanji | 常用漢字表にない漢字 |
| Ⅰ-5-(1)-ア | ja-no-mixed-period | 文末の句点「。」 |
| Ⅰ-5-(1)-ア | comma | 読点「`，`」 |
| Ⅰ-4-エ | fullwidth-alnum | 全角の英数字 |
| Ⅰ-4-エ | alnum-space | 直接隣り合う半角の英数字と和文（ひらがな、カタカナ、漢字） |
| Ⅲ-1-ウ | past-datta | 文末と、「が」「ので」などを末尾に持つ節の「だった」 |

textlint の規則は tools/check/.textlintrc.json で有効にしている。textlint は npx で呼び、パッケージの版は lint.py の `PACKAGES` で固定した。初回は npx がパッケージを取ってくるので時間がかかる。

| パッケージ | 版 |
|---|---|
| textlint | 15.8.0 |
| textlint-rule-no-double-negative-ja | 2.0.1 |
| textlint-rule-no-doubled-joshi | 5.1.1 |
| textlint-rule-ja-no-redundant-expression | 4.0.1 |
| textlint-rule-ja-hiragana-keishikimeishi | 1.1.0 |
| textlint-rule-ja-hiragana-fukushi | 1.3.0 |
| textlint-rule-ja-hiragana-hojodoushi | 1.1.0 |
| textlint-rule-joyo-kanji | 0.0.2 |
| textlint-rule-ja-no-mixed-period | 3.0.2 |

ja-hiragana-fukushi は、規則の辞書から次の 8 語を除いた tools/check/ja-hiragana-fukushi.yml を `rulePath` で読む。公用文ではこの 8 語を漢字で書くからである。8 語は、次のとおりである。

- 更に
- 既に
- 飽くまで
- 正に
- 若しくは
- 最も
- 僅か
- 正しく

各語の根拠は tools/check/hiragana-exclude.tsv にある。次の表は、8 語のうち 5 語の、解説での扱いを示す。

| 語 | 公用文の扱い（解説/Ⅰ_表記の原則/1_漢字の使い方.md） |
|---|---|
| 更に | 副詞の「更に」は漢字で書く（（3）イ） |
| 若しくは | 漢字で書く接続詞（（3）イ） |
| 既に、飽くまで、正に | 漢字で書く。解説・広報等では仮名で書くこともある（（3）オ） |

形態素解析は「更に」を常に副詞とする。接続詞の「さらに」を「更に」と書いた箇所は、目で確認する。ja-hiragana-keishikimeishi と ja-hiragana-hojodoushi は、全ての語を指摘の対象に保持する。どの語も、解説の例と同じく仮名で書く語か、解説に例のない語である。

次のものは、Python で探す。

- 読点「`，`」
- 全角英数字（`０-９`、`Ａ-Ｚ`、`ａ-ｚ`）
- 直接隣り合う半角の英数字と和文（alnum-space）
- 文末と、「が」「ので」などを末尾に持つ節の「だった」（past-datta）

次のものは、検索の対象の外にする。

- コードブロック
- インラインコード
- 数式（`$…$`、`$$…$$`、` ```math `）
- URL
- リンク先のパス

「だったら」と、かぎ括弧で引いた「だった」は past-datta の対象の外にする。`--json` の各要素は file、line、column、rule、check、message、quote を持つ。quote は該当の文字列で、textlint の指摘ではその位置を含む文である。`--no-textlint` を付けると、Python の検査だけを行う。

## structure.py

```
python tools/check/structure.py .work/units/coga/design-guide/objective-3/use-clear-words.md .work/ja/W3C-COGA-JP/design-guide/objective-3/use-clear-words.md
```

原文と訳文のユニットで次の数を計数し、表にして列挙する。数が違う行には「← 不一致 [基-2-(1)-ウ]」が付く。formalization.md の 3 個（段落、箇条、例文）に、見出しと表の行を加えた。

| 項目 | 数え方 |
|---|---|
| 段落 | 空行で区切った地の文のブロック。見出し、箇条、表は別の項目で数え、コードブロックは除く |
| 箇条 | 行頭が `-`、`*`、`+`、`1.` の項目。入れ子の項目も計数する |
| 例文 | パターンの Use と Avoid に並ぶ例の数 |
| 見出し | `#` を先頭に持つ行 |
| 表の行 | 表の本体の行。見出しの行と区切りの行は数えない |

例文は、Use と Avoid のラベルの段落を手掛かりに計数する。

- ラベルの段落は、行全体を太字にした、コロンを末尾に持つ 20 字以内の 1 行とする。原文の `**Use:**` と `**Avoid:**`、訳文の `**使う例：**` と `**避ける例：**` がこれに該当する。全角のコロンと、太字の外に置いたコロンも同じに扱う。
- ラベルの直後が箇条なら、その最上位の項目を 1 個ずつ例文として計数する。項目の中の字下げした段落と入れ子の箇条は、その項目の一部とする。
- ラベルの直後が段落なら、例文を 1 個と計数する。「Designs that make mistakes less likely. For example:」の段落の後に箇条が続く形（design-forms-to-prevent-mistakes など）がこれに該当する。
- `This includes:` や `For example:` のように太字のない行の後の箇条は、箇条にだけ計数する。

計数の方法はラベルの形で決定されるので、訳文のラベルをどう訳しても同じ計数の方法になる。訳文でもラベルの行は太字の 1 行にする。

HTML コメント（ユニットの先頭の `<!-- id: ... -->` など）は除き、行頭の `>` は外してから計数する。

## terms.py

```
python tools/check/terms.py .work/units/coga .work/ja/W3C-COGA-JP
python tools/check/terms.py .work/units/coga/design-guide/objective-3/use-clear-words.md .work/ja/W3C-COGA-JP/design-guide/objective-3/use-clear-words.md
```

docs/md-ref/glossary.md の表（英語、訳語、根拠、注記の 4 列）を読み、原文と訳文の組ごとに調査する。英語と訳語の欄が埋まった行を全て使う。根拠と注記の欄は、表を発見する手掛かりにだけ使う。

- 引数は「原文 訳文」の組で列挙する。2 個ともディレクトリーなら、同じ相対パスの .md を組にする。
- 英語の語は、大文字と小文字を同じに扱い、前後に英字が続かない箇所に適用する。語の末尾の s と es にも適用する。英語の欄に「、」で列挙した語は、どれか 1 個が原文にあれば該当とする。
- 訳語は、訳文の中にそのままの文字列があるかで調査する。HTML タグと太字の `**` は外してから探す。

出力の各行は、英語の語が原文にあり、訳語が訳文にない組である。glossary.md のとおり、理由をログに書いて例外にするか、訳文を修正する。訳文のファイルがない組も出力に出る。用語集は `--glossary` で別のファイルを渡せる。

## rules_management.py

```
python tools/check/rules_management.py
```

docs/waiso/rules/management/ の規則の表と、各ファイルの「判定者、重大、件数の理由」の表を読み、次の 7 個を確認する。結果の表示は、項目ごとに OK か NG である。`--json` はない。

1. 全ての規則が、規格、箇条、水準、判定者、分野を持つ。
2. 全ての規則が、重大と件数の理由を持つ。判定者が P でない規則は、判定者の理由も持つ。
3. tree.md「プロファイルの祖先と型の制約」の三つの式が成り立つ。
4. threshold が artifact の規則が、review.md の $Q^{\varnothing}$ の式を満たす。
5. 判定者が LH の規則の範囲が、S でない。
6. management/checks.md の 13 個の検査の各々に、規則が 1 件以上ある。
7. 水準が本文か無料の規則の箇条について、その箇条を含む原文のユニットが .work/units/waiso/units.jsonl にある。

## rules_docs.py

```
python tools/check/rules_docs.py
```

管理システムの src/WAISO-harness/waiso/rules.py で規則の表を読み、ID が WI- を先頭に持つ行について、次の 7 個を確認する。結果の表示は、項目ごとに「成り立つ」か「成り立たない」である。`--json` はない。

1. 規格、箇条、水準、判定者、分野の列に値がある。分野は Docs である。
2. 各ファイルの「判定者、重大、件数の理由」の表で、重大と件数の理由が空でも、値のない印でもない。
3. tree.md「プロファイルの祖先と型の制約」の三つの式。対象の型が $Y_{\text{Docs}}$ の 8 個に入り、ほかの分野の規則の対象の型と $Y_0$ に重ならない。範囲が S の規則の検査が、Docs の 10 個の検査か、waiso_auth の 3 個の検査である。
4. パラメーターの threshold が artifact の規則の判定者が P で、対象の型の形式が qmd か markdown である。
5. 判定者が LH の規則の範囲が S でない。
6. documentation/checks.md の 10 個の検査の各々を、検査の列に持つ規則がある。
7. 水準が本文か無料の規則の箇条ごとに、その箇条のユニットが .work/units/waiso/units.jsonl か docs/md-ref/WAISO-JP/ にある。ASD-STE100 の箇条 4.1 のユニットの ID は rule-4.1 で、Diátaxis のユニットの ID は、節の名前を英小文字とハイフンにした文字列である。

## rules_math.py

```
python tools/check/rules_math.py
python tools/check/rules_math.py --json
```

docs/waiso/rules/math/ の規則の表（README.md を除く）と、各ファイルの「判定者、重大、件数の理由」の表を読み、次の 7 個を確認する。結果の表示は、項目ごとに「合格」か「不合格」で、不合格の項目には規則の ID と理由を出す。最初に、規則の数と、検査ごとの規則の ID を出す。

1. 規格が standards.tsv にあり、箇条、水準、判定者の列に値がある。分野は Math である。
2. 重大と件数の理由が、空でも「なし」でもない。判定者が LH の規則では、判定者の理由も、空でも「なし」でもない。前の版の、値のない印の罫線の記号も、「なし」と同じに読む。
3. tree.md「プロファイルの祖先と型の制約」の三つの式。分野ごとの型は、次の三つから読み、互いに素であることを確認する。型の表を持たない分野（今は PCB）の型は、この確認に入らない。
   - docs/waiso-auth/ の各分野の formalization.md にある、見出しが「型 $y \in Y_d$」の表
   - documentation/formalization.md の $Y_{\text{Docs}}$ の式
   - formalization/tree.md の $Y_0$ の式

   範囲が S の規則の検査が、$K_0$ と、Math、SW、Docs の検査の和にある。対象の型が、Math、SW、Docs の型の和にある。
4. パラメーターの threshold が artifact の規則の判定者が P で、compare と tolerance があり、対象の型の形式が qmd（Quarto のマークダウン）、markdown、TPL（管理システムが出力するタスクの計画）の JSON のどれかである。
5. 判定者が LH の規則の範囲が S でない。
6. math/formalization.md「検査」の 8 個の検査の各々を、テストの列に持つ規則がある。前の版の見出し「検査」の表も、同じ列として読む。値のないセルは「なし」で、前の版の罫線の記号も同じに読む。
7. 水準が本文か無料の規則の箇条ごとに、その箇条のユニットのファイルが、docs/md-ref/WAISO-JP/ か .work/units/waiso/ の規格のディレクトリーにある。規格のディレクトリーの名前は、規格の ID を英小文字とハイフンにした名前である。箇条の「附属書 B」は annex-b に、「Cor.1 の 6.1」は cor1-6.1 に、「4.2〜4.21」は 4.2 から 4.21 までの 20 個に読み替える。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 記録なし | 最初の版。日付ごとの変更の記録はない |
| 2026-11-29 | 規則の表を確認する rules_management.py、rules_docs.py、rules_math.py の行と節を追加した。範囲、参照するドキュメント、変更の履歴の節を追加した |
| 2026-11-29 | rules_math.py が、列の見出し「テスト」と、値のないセルの「なし」を読むようにした |
