# waiso_for_docs の設計

## 範囲

このファイルは、プロファイル Docs を出力するパッケージ waiso_for_docs の設計を規定する。読み手は、コードを記載するメインエージェントと、設計を承認する人間である。このファイルは、SW のプロジェクトの成果物 SDD（ソフトウェア設計ドキュメント）の一部である（[profiles/bootstrap-docs-management-math-design.md](../profiles/bootstrap-docs-management-math-design.md)「SW の工程の表の成果物」）。

検査の式は [checks.md](checks.md) に、型と必須の項目は [formalization.md](formalization.md) にある。このファイルは、その式を計算するモジュールと関数を決定する。3 個のパッケージ（Docs、MG、Math）の外の変更は、共通の部分の設計にある。ツールの動作について、調査と実装のどちらでも確認していない主張には、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization.md](formalization.md) | $Y_{\text{Docs}}$、$R(y)$、$\mathrm{miss}$、$\mathrm{unresolved}$、$\mathrm{deliv}$ |
| [checks.md](checks.md) | 10 個の検査の入力、kind、違反の式 $\psi_q$、$\Theta^{0}_{\text{Docs}}$ |
| [rule-candidates.md](rule-candidates.md) | 検査を使用する規則の候補 WI-1〜WI-47 |
| [formalization/tree.md](../formalization/tree.md) | $\Pi_d$、型の決定の方法、読み込みの順序 |
| [formalization/review.md](../formalization/review.md) | 判定の値、成果物が記載するしきい値 $Q^{\varnothing}$ |
| [profiles/bootstrap-docs-management-math-code.md](../profiles/bootstrap-docs-management-math-code.md) | フェーズ 3 の作成するものと合格基準 |
| [profiles/bootstrap-docs-management-math-design.md](../profiles/bootstrap-docs-management-math-design.md) | 3 個のパッケージに共通の部分の設計 |
| src/WAISO-harness/waiso_for_design/README.md | 既にあるパッケージの構成 |

## 略語

| 略語 | 元の用語 |
|---|---|
| SDD | ソフトウェア設計ドキュメント（Software Design Document） |
| STE | ASD-STE100 Simplified Technical English |
| YAML | qmd のヘッダーに使用するデータの形式（YAML Ain't Markup Language） |
| JSON | JavaScript Object Notation |
| API | Application Programming Interface |
| GUI | グラフィカルユーザーインターフェース（Graphical User Interface） |
| TBD、TBR | to be determined、to be resolved |
| SW、MG | Software、Management の分野 |

## モジュールの構成

パッケージのファイルとディレクトリーは、次の木のとおりである。外部のライブラリーを使用する処理は jobs/ に置く。runner.py は、.py を uv の環境で、.mjs を Node.js で実行する。

```
waiso_for_docs/
├── README.md
├── __init__.py
├── blocks.py
├── prose.py
├── items.py
├── deliv.py
├── runner.py
├── plugin.py
├── jobs/
│   ├── README.md
│   ├── blocks.py
│   ├── nouns.mjs
│   └── lid.py
└── checks/
    ├── README.md
    ├── __init__.py
    ├── structure.py
    ├── status.py
    ├── sentence.py
    ├── link.py
    ├── terms.py
    ├── language.py
    └── readability.py
```

| パス | 役割 |
|---|---|
| \_\_init\_\_.py | 分野の名前 DOMAIN = Docs、型の集合 TYPES = $Y_{\text{Docs}}$ の 8 個、工程の表のパス PROCESS_MD、工程のモデルの名前 MODEL |
| blocks.py | ドキュメントのブロックの列と、見出しの木 $H(\delta)$。jobs/blocks.py の結果を、ファイルの SHA-256 ごとに 1 回だけ計算して使い回す |
| prose.py | 地の文 $\mathrm{prose}(\delta)$ と、文、段落、行への分割の方法（checks.md「地の文」） |
| items.py | 必須の項目 $R(y)$ の既定の値と、$\mathrm{has}_r(\delta)$、$\mathrm{miss}(\delta)$。MG の検査 mg-items も、このモジュールを使用する |
| deliv.py | 成果物の条件 $\mathrm{deliv}(\delta)$（formalization.md「成果物の条件」） |
| runner.py | jobs/ のスクリプトの版の固定 PINS と、実行する関数 run |
| jobs/blocks.py | markdown-it-py で参照したブロックの列を JSON で返す |
| jobs/nouns.mjs | kuromoji で文を形態素に分け、名詞の連なりの長さを返す |
| jobs/lid.py | fastText の lid.176 で、行ごとの言語を返す |
| checks/\_\_init\_\_.py | 10 個の検査と、型 $Y_{\text{Docs}}$ の登録 |
| checks/structure.py | 構造の検査 docs-items、docs-numbering、docs-placeholder |
| checks/status.py | docs-status |
| checks/sentence.py | 文と段落の量の検査 docs-sentence、docs-paragraph |
| checks/link.py | docs-link |
| checks/terms.py | docs-terms |
| checks/language.py | docs-language |
| checks/readability.py | docs-readability |
| plugin.py | 管理システムへのつなぎ。工程の表の登録と、API の deliv |

モジュールは、.py と .mjs の 18 個である。

### 検査の名前

接頭辞のない名前では、Docs と MG の items が重なり、waiso_auth.checks.register が登録を拒む。そこで、Docs の検査の名前に、Software の sw- と同じ形の接頭辞 docs- を付ける。checks.md と rule-candidates.md の名前も同じである。

## 既にあるコードとの接続

### 登録

plugin.py の init(store) は、次の順に呼ぶ。

1. `import waiso_for_docs.checks` で、検査と型を登録する。checks/\_\_init\_\_.py は、`waiso_auth.checks.register(検査の辞書, DOMAIN)` と `waiso_auth.artifact.register_types(TYPES, DOMAIN)` を呼ぶ。
2. `waiso_auth.process.register(MODEL, PROCESS_MD, domain=DOMAIN)` で、[process.md](process.md) の成果物の表を organize に登録する。

Docs はプロファイルの依存の木の根なので、`artifact.depends` を呼ばない。親が Docs の 5 個のプロファイルが、`artifact.depends(自分の分野, "Docs")` を呼ぶ。5 個の分野は、tree.md「プロファイルの祖先と型の制約」の $E_\Pi$ にある。qmd と markdown の型は、waiso_auth.artifact.types が YAML の type から決定する。そのため、拡張子の登録 `artifact.register` は呼ばない。

plugin.py の定数の値は、次のとおりである。

- NAME：waiso-for-docs
- DEPENDS：("waiso-auth",)
- TOOLS：空の辞書
- GUI_VIEWS：None

API は GET /api/waiso-for-docs/deliv?path= の 1 個で、deliv.py の値を返す。

### ドキュメントの解析

blocks.py は、jobs/blocks.py を `waiso_auth.jobs.run` で実行する。jobs/blocks.py は、markdown-it-py でファイルを参照する。mdit-py-plugins のプラグイン front_matter と dollarmath も使用する。返す JSON は、ブロックの列である。各ブロックは、次の値を有する。

| キー | 値 |
|---|---|
| kind | heading、paragraph、list_item、table_cell、code、math、quote、html、front_matter、div のどれか |
| raw | コードなどを除く前の、ブロックの文字列 |
| line | ファイルの行の番号（最初の行を 1 とする） |
| level | 見出しの「#」の数。列の項目では入れ子の深さ |
| ordered | 番号付きの列の項目か |
| text | 行の中のコード、数式、URL を除いた文字列 |
| id | 見出しの識別子。{#id} を記載した見出しではその値で、ほかでは pandoc の auto_identifiers の規則で作成した値（仮説） |

Quarto の div の行（`:::` を先頭に有する行）は、markdown-it-py が段落の文字列として参照する（仮説）。そこで、jobs/blocks.py は、参照する前に div の行を空行に置き換え、div の属性（`{#thm-a}` など）を kind が div のブロックとして返す。Math の math-theorems が、この div のブロックを使用する。

prose.py の関数は、次の 4 個である。

| 関数 | 値 |
|---|---|
| prose(file, cells=True) | 地の文のブロックの列。cells が偽のとき、表のセルを除く |
| sentences(block) | 「。」かブロックの終わりで区切った文の列 |
| paragraphs(file) | 段落のブロックの列 |
| lines(file) | 地の文の行の列（表のセルを除く） |

YAML のヘッダーは、入れ子の値と日付を参照する `waiso_auth.thresholds.header` で参照する。

### しきい値

docs-readability は、規則 WI-38 の $Q^{\varnothing}$ の検査である。規則のパラメーターに、次のキーを記載する（checks.md「しきい値」）。

- threshold: artifact
- compare: >=
- tolerance

検査は、記録から計算した $\hat v_q(\delta)$ を value に有する行を 1 行返す。値と日付の条件は、`waiso_auth.thresholds.judge` が判定する。

ほかの 9 個の検査のしきい値は $\Theta^{0}_{\text{Docs}}$ で、規則のパラメーターの JSON から参照する。パラメーターがないときは、checks.md「しきい値」の既定の値を使用する。既定の値は、各モジュールの定数 DEFAULTS に記載する。

### 検査が使用する organize の状態

docs-status と deliv.py は、成果物の表の行の状態 $\sigma(\delta)$ と、承認したときの成熟度 $\hat\mu(\delta)$ を参照する。waiso_auth.process.target_maturity は、パスから行を探す処理を有する。この処理を関数 `process.row(store, path)` に分割する。この関数を使用するのは、次の 3 個である。

- target_maturity
- docs-status
- deliv.py

検査の関数は (file, params) を引数に有し、Σ を引数に有しない。そこで、waiso_auth.process に init(store) を追加する。waiso_auth.plugin.init は、process.init を呼ぶ。この変更は、共通の部分の設計にある。

## 検査ごとの設計

全ての検査は、引数 (file, params) を有し、`waiso_auth.checks.finding` の形の行の列を返す。行は value と kind を有する。判定に必要な値がないときは、`waiso_auth.checks.MissingData` を送信する。そのとき、規則の判定の値は情報不足になる。

| 検査 | 入力の型 | 計算 | kind | 使用する既存の関数 |
|---|---|---|---|---|
| docs-items | $Y_{\text{Docs}}$ と $Y_0$ の qmd、markdown | items.miss(file, keys)。$y(\delta) = \mathrm{type}(\delta) \cap Y_{\text{Docs}}$ が 2 個以上の型を有するとき、MissingData | missing-field、missing-section、empty-section | artifact.types、thresholds.header |
| docs-status | 同上 | $\mathit{status}(\delta) \notin \mathcal{M}_\mu \lor (\sigma(\delta) = \text{承認} \land \mathit{status}(\delta) \ne \hat\mu(\delta))$。$\mathcal{M}_\mu$ は organize.plan.MATURITY | status-unknown、status-mismatch | process.row |
| docs-placeholder | 同上 | 地の文の正規表現 `\bTB[DR]\b` の位置 | tbd、tbr | prose.prose |
| docs-numbering | 同上 | 見出しの木で $\psi_{\mathrm{num}}(h)$ が偽の見出し | depth、single-child、hanging | blocks.headings |
| docs-sentence | 同上 | 文ごとの 6 個の量と、しきい値の比較 | length-ja、comma、kanji-run、noun-run、length-en、semicolon | prose.sentences、runner.run（nouns.mjs、lid.py） |
| docs-paragraph | 同上 | 段落の文の数 $> 6$ | sentences | prose.paragraphs |
| docs-link | 同上 | 参照先のファイルかアンカーがないリンク | broken | blocks.blocks |
| docs-terms | 同上 | $\lvert J_\delta(t) \rvert \ge 2$ の用語 $t$ | inconsistent | waiso.terms.entries（共通の部分の設計で追加する。） |
| docs-language | 同上 | $\mathrm{cand}(\delta)$ の行 | line | prose.lines、runner.run（lid.py） |
| docs-readability | 同上 | 記録の 5 個の値から、Lee の式で $X$ を計算する | readability | thresholds.judge |

### docs-items

items.py の定数 DEFAULTS は、formalization.md「必須の項目 R(y)」の表の行を、キーごとに有する。各行は、5 個の値 key、where、names、types、cond を有する。types は、その項目を求める型の集合である。全ての型に求める項目では、types は $Y_{\text{Docs}}$ の 8 個の型と値 none を有する。none は、15289 の型を有しないドキュメントを表す。

型「記録」の WD-16 の欄は、次の YAML のキーである。

- recorded
- target
- tool
- tool_version
- result

初めの 4 個は、Neuralware の評価の記録の共通のキーと同じである。

規則のパラメーターは、次の 2 個のキーを持てる。

| キー | 値 |
|---|---|
| items | この規則が判定する項目のキーの列。省くと全ての項目 |
| names | キー → 見出しの名前の集合 $N_r$。省いたキーは DEFAULTS の値 |

一つの検査を複数の規則（WI-1、WI-2、WI-6〜WI-9）が使用するので、規則ごとに items を記載して受け持つ項目を分担する。$\mathrm{has}_r(\delta)$ は、次のように計算する。

- where が yaml の項目：thresholds.header の値で、キーの値が None、空の文字列、空の列のどれでもない
- where が heading の項目：blocks.headings の見出しのうち、先頭の番号を除いた名前が $N_r$ にあり、$\mathrm{body}(h)$ のブロックの数が 1 以上である
- where が list の項目：ordered が真の list_item のブロックが 1 個以上ある

$\mathit{cond}_r$ を有する項目は、「記号と略語」の 1 個である。条件は、次のどちらかである（仮説）。

- 地の文に、大文字のラテン文字の 2 字以上の連なりを有する語がある
- ドキュメントが数式のブロックを有する

見出しはあるが $\mathrm{body}(h) = \emptyset$ の項目は、kind を empty-section にする。見出しも YAML の欄もない項目は、where で kind を決定する。yaml の項目は missing-field、heading と list の項目は missing-section である。

### docs-numbering

$\ell_0(\delta)$ は、本文に level が 1 の見出しがあれば 2、なければ 1 である。$\mathrm{level}(h) < \ell_0(\delta)$ の見出し（題名）は、木の根にして判定しない。$\mathrm{ch}(h)$ と $\mathrm{hang}(h)$ は、blocks.headings が返す木で計数する。$\mathrm{hang}(h)$ は、$h$ と最初の子の見出しの間のブロックの数である。kind は、$\psi_{\mathrm{num}}$ の 3 個の項のうち偽になった項で決定する。

### docs-sentence

文の言語は、jobs/lid.py の判定 $\mathrm{lid}(s)$ で決定する。$\mathrm{lid}(s) = \text{en}$ の文が英文で、ほかの文が和文である。6 個の量の計算は、次のとおりである。

| kind | 計算 | 計算する場所 |
|---|---|---|
| length-ja | 文の文字の数 | prose.py の文字列 |
| comma | 「、」の数 | 同上 |
| kanji-run | 正規表現 `[一-鿿々〆ヵヶ]+` の最も長い一致の長さ（仮説：textlint の max-kanji-continuous-len と同じ文字の範囲） | 同上 |
| noun-run | kuromoji の品詞が名詞の形態素の続く数の最大。品詞の細分類 1 が数か接尾の形態素は計数しない | jobs/nouns.mjs |
| length-en | STE の 8.5〜8.7 で計数した語の数 | sentence.py |
| semicolon | 「;」と「；」の数 | prose.py の文字列 |

jobs/nouns.mjs は、ファイルにある全ての和文を受け取り、文ごとの値を返す。入力は、標準入力の JSON の列である。length-en のしきい値は、手順の段の文では 20、ほかの文では 25 である。手順の段は、$y(\delta) = \text{手順}$ のドキュメントで、ordered が真の list_item の中の文である。

### docs-link

リンクは、ブロックの raw から取り出す。判定するのは、スキーム（http: など）を有しない参照先である。参照先のパスは、ドキュメントのディレクトリーからの相対パスとして参照する。アンカー `#id` は、ファイルの中の位置の名前である。検査は、アンカーを参照先の見出しの id と比べる。

### docs-terms

$T$ は、waiso の用語集の表（docs/md-ref/WAISO-JP/glossary.md と、そのリンク先の表）の、英語と訳語の対である。読み込みは、terms.py が行う。terms.py は、共通の部分の設計で waiso に追加する。$J_\delta(t)$ は、地の文に出る $t$ の書き方の集合である。英語の見出し語は、大文字と小文字を区別せず、英字の語の境界で探す。和訳の語は、文字列の一致で探す。違反の行の value は、$J_\delta(t)$ の書き方を「、」で列挙した文字列である。

### docs-language

lines(file) の各行の文字列を、jobs/lid.py に 1 回で与える。jobs/lid.py は、fasttext の load_model で lid.176 を参照し、行ごとに最も確率の高い言語を返す。ラベル `__label__ja` の言語コードは、language_code のハイフンの前の部分と比べる（仮説）。規則 WI-36 は $\eta = L$ なので、verify.run はこの検査を呼ばない。エディターの検閲の回に、waiso_auth.rules.censor_text が、この検査の行を候補として節に加える。この変更は、共通の部分の設計にある。

### docs-readability

記録は、jReadability の出力の値を写した JSON のファイルで、次のキーを有する。

| キー | 値 |
|---|---|
| tool、version | jReadability と、その版 |
| target | 評価したドキュメントのパス。記録のディレクトリーからの相対パス |
| mean_length、kango、wago、verb、particle | $\bar\ell$、$r_{\text{漢語}}$、$r_{\text{和語}}$、$r_{\text{動詞}}$、$r_{\text{助詞}}$ |

検査は、Lee の式 $X = -0.056\,\bar\ell - 0.126\,r_{\text{漢語}} - 0.042\,r_{\text{和語}} - 0.145\,r_{\text{動詞}} - 0.044\,r_{\text{助詞}} + 11.724$ で $\hat v_q(\delta)$ を計算する。$r$ の単位は百分率である（仮説）。

## 成果物の条件の計算

deliv.py の `deliv(store, path)` は、$\mathrm{deliv}(\delta)$ の 7 個の項を、それぞれ真か偽で返す。項ごとの計算は、次のとおりである。

- 行、状態、成熟度：process.row と organize.plan.required
- miss：items.miss
- unresolved：docs-placeholder の行
- submit：verify.latest と review.submit
- hum：process.passes と同じ計数の方法


## 外部のツール

| ツール | 版 | 使用する検査 | 置く場所 |
|---|---|---|---|
| markdown-it-py | 4.3.0 | 全て | uv のキャッシュ。runner.py の PINS で版を固定する |
| mdit-py-plugins | 0.7.0 | 全て | 同上 |
| kuromoji | 0.1.2 | docs-sentence | npm の既定のキャッシュ |
| fasttext-wheel と lid.176 | 0.9.2（numpy<2） | docs-sentence、docs-language | fasttext-wheel は uv のキャッシュ。lid.176.ftz は、環境変数 WAISO_LID_MODEL か roots の下の waiso-tools/lid/ で探す |

lid.176 がないとき、docs-sentence と docs-language は MissingData を送信する。

## 試験の設計

この節の内容は、[design-tests.md](design-tests.md) にある。

## 確認する点

- jReadability の出力の 5 個の値の単位
- STE の 8.5〜8.7 の語の計数の方法を、sentence.py の関数にそのまま記載できるか
- pandoc の auto_identifiers の規則が、日本語の見出しで、Quarto の描画と同じ id を作成するか

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
| 2026-11-28 | 検査の名前の節を、checks.md の名前の修正に合わせた。指摘に従い文を修正した |
| 2026-11-28 | 実装に合わせて、WD-16 の欄のキーと外部のツールの版を記載し、確認する点の 3 項目を除いた。指摘に従い、並びを箇条書にし、係り方の分かりにくい文を修正した。節「YAML のヘッダー」の文は、節「ドキュメントの解析」に移した |
| 2026-11-30 | 構造の規則 F-1 の字数の最大値を超えたので、節「試験の設計」を [design-tests.md](design-tests.md) に分割した。語彙を分野の標準の用語に修正した |
