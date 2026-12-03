---
name: waiso-for-design
description: デザインの成果物を作り、認証官に出す前に規格に沿って審査する。デザイントークンを、DTCG（W3C の Design Tokens Community Group）の形式の JSON で作るときに使う。ベクター画像（SVG）とスタイルシート（CSS）を作るときにも使う。画面（HTML）とラスター画像（PNG）を作るときにも使う。音声（WAV）を作るときにも使う。コントラスト比と文字の間隔を検査するときにも使う。ポインターの的の大きさと色差を検査するときにも使う。音声のラウドネスと true-peak を検査するときにも使う。評価の報告書と検査の結果の記録を qmd で書くときにも使う。美しさや色の調和など、見た目を判定する規則を、人間とエディターが評定するときにも使う。Design の工程の表で、工程のレビュー（システム要求レビュー SRR から運用準備レビュー ORR まで）に出す成果物を準備するときにも使う。評価の結果で前の活動に戻り、レビューを再実行するときにも使う。審査の共通の手順はスキル waiso-auth に、規格のデータはスキル waiso にある。
---

# waiso-for-design でデザインを作り、審査する手順

waiso-for-design は、デザインのプロファイルである。分野の名前は Design である。waiso-for-design は、waiso-auth に次のものを追加する。

- Design の検査
- Design の成果物の型
- Design の工程の表
- 評価の結果で前の活動に戻ったときの再実行

Design のプロファイルは、審査に加えて、デザインを提供する。提供は、作成と審査の繰り返しである。

スキル waiso-auth には、次の手順がある。

- 成果物の型の決定の方法
- 判定の値
- 所見の分類と扱い
- 提出の条件
- レビューを通る条件

規格の一覧、和訳、用語集、規則の表を読む手順は、スキル waiso にある。

パスは全て、WASo-JP のリポジトリーのルートからの相対パスである。設計の理由は、次のファイルにある。

- docs/waiso-auth/design/formalization.md：Design のプロファイルの規格、成果物の形式、検査の一覧、判定者、提供の流れ、工程
- docs/waiso-auth/design/checks.md：8 個の検査の式、しきい値と出典、指摘の形、ツールの版
- docs/waiso-auth/design/headers.md：評価の報告書と検査の結果の記録の YAML の欄
- docs/waiso-auth/design/process.md：Design の工程と成果物の表
- docs/waiso-auth/decisions.md の決定 33、36、37、39、41、42、44：規格、成果物の形式、評定、しきい値、再実行

実装は src/WAISO-harness/waiso_for_design にある。モジュールの一覧は、src/WAISO-harness/waiso_for_design/README.md にある。サブエージェントは、src/WAISO-harness のファイルを変えない。

## 略語

| 略語 | 元の用語 |
|---|---|
| DTCG | W3C の Design Tokens Community Group |
| WCAG | W3C のウェブコンテンツのアクセシビリティー指針（Web Content Accessibility Guidelines） |
| W3C、EBU | World Wide Web Consortium、欧州放送連合（European Broadcasting Union） |
| PCB、CAD | プリント基板（Printed Circuit Board）、コンピューターによる設計（Computer-Aided Design） |
| SRR | システム要求レビュー（System Requirements Review） |
| PDR | 基本設計レビュー（Preliminary Design Review） |
| CDR | 詳細設計レビュー（Critical Design Review） |
| QR | 適格性確認レビュー（Qualification Review） |
| AR | 受入れレビュー（Acceptance Review） |
| ORR | 運用準備レビュー（Operational Readiness Review） |
| SVG | ベクター画像の形式（Scalable Vector Graphics） |
| CSS | スタイルシートの言語（Cascading Style Sheets） |
| HTML | ウェブページの記述言語（HyperText Markup Language） |
| PNG | ラスター画像の形式（Portable Network Graphics） |
| WAV | 音声のファイルの形式（Waveform Audio File Format） |
| PCM | パルス符号変調（Pulse Code Modulation） |
| LUFS | フルスケールを基準にしたラウドネスの単位（Loudness Units relative to Full Scale） |
| dBTP | true-peak のレベルの単位（decibels True Peak） |
| CIE | 国際照明委員会（Commission internationale de l'éclairage） |
| CIEDE2000 | CIE の色差の式。色差を $\Delta E_{00}$ と書く |
| qmd | Quarto が読む Markdown のファイルの形式（Quarto Markdown） |
| SHA-256 | ハッシュ関数の一つ（Secure Hash Algorithm 2 の 256 ビット版） |

## 成果物の型

Design の成果物の型は、次のとおりである（docs/waiso-auth/design/formalization.md の「成果物の形式」）。

| 型 | 形式 | 決定の方法 |
|---|---|---|
| トークン | DTCG の形式の JSON | 拡張子が .tokens.json か .tokens |
| ベクター画像 | SVG 2 | 拡張子が .svg |
| スタイルシート | CSS | 拡張子が .css |
| 画面 | HTML | 拡張子が .html か .htm |
| ラスター画像 | PNG | 拡張子が .png |
| 音声 | WAV（リニア PCM） | 拡張子が .wav |
| 利用の状況の記述 | qmd | YAML の type |
| ユーザーの要求 | qmd | YAML の type に「ユーザーの要求、要求仕様」と書く。こうすると、要求仕様の規則も当たる |
| 評価の報告書 | qmd | YAML の type |
| 検査の結果の記録 | qmd | YAML の type |

拡張子が .json のファイルは、名前が .tokens.json で完了するときだけ、トークンになる。

PNG を SVG か HTML から描画したときは、元のファイルを PNG の依存に登録する。元のファイルが変わると、PNG の成果物は「要更新」になる。

## 成果物の作り方

### トークン

トークンのファイルは、DTCG の Format Module 2025.10 と Color Module 2025.10 に従って書く。検査 tokens-syntax は、次の点を見る（docs/waiso-auth/design/checks.md の「tokens-syntax」）。

- $value を持つ JSON のオブジェクトがトークンで、ほかのオブジェクトがグループである。
- トークンとグループの名前の先頭に $ を置かない。名前に {、}、. を入れない。
- 型は、次の順に探す。
  1. トークンの $type
  2. 先祖のグループの $type
  3. 参照先のトークンの型
- 型は、次の 13 個のどれかにする。
  - color、dimension、fontFamily、fontWeight、duration、cubicBezier、number
  - strokeStyle、border、transition、shadow、gradient、typography
- 参照は {a.b} か $ref で書く。参照の先がないか、参照が循環すると、違反になる。
- 色の colorSpace は、次の 14 個のどれかにする。components の要素は 3 個にし、alpha は 0〜1 にする。
  - srgb、srgb-linear、hsl、hwb、lab、lch、oklab、oklch
  - display-p3、a98-rgb、prophoto-rgb、rec2020、xyz-d65、xyz-d50
- dimension の unit は px か rem にする。duration の unit は ms か s にする。

コントラスト比と色差の検査が読む値は、トークンの $extensions の "org.waiso" の項目に書く。

| 書く場所 | 項目 | 各項の形 | 検査 |
|---|---|---|---|
| 型が color のトークン | contrast | {"against": 背景の色のトークン, "use": 用途} | contrast |
| 型が color のトークン | distinct | {"from": 区別する色のトークン} | color-difference |
| 型が color のトークン | match | {"to": 合わせる色のトークン} | color-difference |
| ファイルの最上位 | thresholds | {"deltaE00-distinct": 数, "deltaE00-match": 数} | color-difference |

use は、text、large-text、non-text のどれかにする。トークンの指定は、参照 {a.b} かトークンの名前で書く。

```json
{
  "color": {
    "$type": "color",
    "background": {"$value": {"colorSpace": "srgb", "components": [1, 1, 1], "alpha": 1}},
    "text": {
      "$value": {"colorSpace": "srgb", "components": [0.1, 0.1, 0.1], "alpha": 1},
      "$extensions": {"org.waiso": {
        "contrast": [{"against": "{color.background}", "use": "text"}],
        "distinct": [{"from": "{color.background}"}]
      }}
    }
  },
  "$extensions": {"org.waiso": {"thresholds": {"deltaE00-distinct": 10, "deltaE00-match": 2}}}
}
```

色差のしきい値は、出典にないので、成果物が書く（決定 42）。ライターは、最初の検査の結果の記録を作った後に、しきい値を変えない。提供の繰り返しの途中でも変えない。しきい値を変えるには、人間が承認し、検査の結果の記録の項に approved_by を書く。

### ベクター画像、スタイルシート、画面、ラスター画像

1. 画面は HTML で書き、スタイルシートを link 要素（rel が stylesheet）で読む。スタイルシートの検査は、そのスタイルシートを読む画面を開いて行う。検査は、その画面を、評価の報告書のディレクトリーの下から探す。報告書がないときは、検査は、スタイルシートの親の親のディレクトリーの下から探す。
2. SVG の文字は text 要素で書く。図形の色は fill か stroke で書く。fill に url(...) のグラデーションかパターンを使うと、コントラスト比は人の確認になる。
3. 非テキストの図形は、属性 role（img、graphics-symbol、graphics-object）か、子の title 要素で示す。
4. PNG の文字と図形の場所は、評価の報告書の欄 regions に書く。PNG だけでは、検査は色の対を作れない。

### 音声

音声は、WAV（リニア PCM）で書く。検査が読めるチャンネルの数は、1、2、6 である。6 チャンネルは、WAVE_FORMAT_EXTENSIBLE のチャンネルマスクが 0x3F のときに限る。目標は、次の値である（EBU R 128）。

- 統合したラウドネス：−23.0 ± 1.0 LUFS
- true-peak のレベル：−1 dBTP 以下

### 評価の報告書

評価の報告書は qmd で書く。検査は、成果物のディレクトリーから親のディレクトリーへ順にたどり、type に「評価の報告書」を含む qmd を探す。欄に書くパスは、その qmd のディレクトリーからの相対パスである。欄 targets に同じ成果物を持つ報告書が 2 個以上あると、検査は欄を読まない。

| 欄 | 内容 | 必須 |
|---|---|---|
| type | 「評価の報告書」 | 必須 |
| targets | 評価した成果物の、パスと SHA-256 の組の列 | 必須 |
| context、requirements | 利用の状況の記述とユーザーの要求の qmd のパス | 必須 |
| method | 評価の方法 | 必須 |
| checks | 検査の結果の記録のパス | 必須 |
| ratings | 美しさ、分かりやすさ、色の調和の規則の評定の記録の ID の列 | 必須 |
| screens | 画面のパスと、ビューポート [w, h]（CSS px）の組の列 | 画面があるとき |
| regions | PNG のパスと、領域の列の組の列 | PNG があるとき |

regions の領域は、次の 4 個のキーを持つ。

| キー | 内容 |
|---|---|
| id | 領域の名前 |
| box | 画素の単位の、左上の座標と幅と高さ [x, y, w, h] |
| use | text、large-text、non-text のどれか |
| fg | 前景の色。"#rrggbb" の形で書く |

```yaml
type: 評価の報告書
screens:
  - path: screens/home.html
    viewport: [390, 844]
regions:
  - path: images/banner.png
    regions:
      - id: title
        box: [24, 16, 320, 48]
        use: large-text
        fg: "#1a1a1a"
```

screens がないとき、画面は 1,280 × 720 で開く。

### 検査の結果の記録

検査の結果の記録は qmd で書き、type に「検査の結果の記録」を含める。欄 checks に、検査ごとの項を列挙する。

| キー | 内容 |
|---|---|
| check | 検査の名前（例：color-difference） |
| path | 検査した成果物のパス |
| theta | 検査に使ったしきい値 |
| date | 検査した日付（YYYY-MM-DD） |
| approved_by | しきい値の変更を承認した人間の名前。変更がない項では書かない |

```yaml
type: 検査の結果の記録
checks:
  - check: color-difference
    path: tokens/base.tokens.json
    theta: {deltaE00-distinct: 10, deltaE00-match: 2}
    date: 2026-11-20
```

記録は、作った後に内容を変えない（規則 WD-17）。各レビューでは、新しい版の記録を別の qmd として作る。

## 検査

1. `waiso_check(path, target, domain="Design")` を呼ぶ。path は、リポジトリーのルートからの相対パスである。target は、拡張子と YAML の type で型が決定されないときの型である。domain は、審査する分野である。
2. 結果の所見を、スキル waiso-auth の「審査」の手順で読み、成果物を修正する。
3. 手順 1 から繰り返す。

Design の検査は、次の 8 個である（src/WAISO-harness/waiso_for_design/checks/README.md）。規則の表の「検査」の列が、この名前を指す。

| 検査 | 対象の型 | 違反の条件 | 規則のパラメーター |
|---|---|---|---|
| contrast | トークン、スタイルシート、画面、ベクター画像、ラスター画像 | 色の対のコントラスト比が、用途のしきい値を下回る | thresholds：用途（text、large-text、non-text）→ しきい値 |
| spacing | 画面、スタイルシート | 文字の間隔を WCAG 2.2 の 1.4.12 の大きさまで広げると、内容が切れる。又は、style 属性で文字の間隔を固定している | なし |
| target | 画面、スタイルシート | ポインターの的が 24 × 24 CSS px より小さい | なし |
| color-difference | トークン | 区別する対の $\Delta E_{00}$ がしきい値より小さいか、合わせる対の $\Delta E_{00}$ がしきい値より大きい。又は、しきい値が最初の記録から承認なしに変わった | なし。しきい値はトークンのファイルが書く |
| loudness | 音声 | 統合したラウドネスが −23.0 ± 1.0 LUFS の外にある | target、tolerance、max（既定は −23.0、1.0、−1.0） |
| true-peak | 音声 | true-peak のレベルが −1 dBTP を超える | 同上 |
| tokens-syntax | トークン | DTCG の形式に反する | なし |
| report-items | 評価の報告書 | 必須の欄がない。又は、targets の成果物が評価の後に変わったか、ない | なし |

contrast の 3 個の規則は、同じ検査を違うしきい値で呼ぶ。

| 規則 | しきい値 | 出典 |
|---|---|---|
| contrast-aa | text は 4.5、large-text は 3 | WCAG 2.2 の 1.4.3 |
| contrast-aaa | text は 7、large-text は 4.5 | WCAG 2.2 の 1.4.6 |
| contrast-nontext | non-text は 3 | WCAG 2.2 の 1.4.11 |

各検査の指摘の行は、区分（違反、人の確認、情報不足）を持つ。規則の判定の値は、行の区分から次のように決定される。

1. 区分が違反の行があれば、違反である。
2. 1 に当たらず、区分が人の確認の行があれば、人の確認である。
3. 1 と 2 に当たらず、区分が情報不足の行があれば、情報不足である。
4. どの行もなければ、合格である。

次のときは、行の区分が人の確認になる。

- axe-core が incomplete を返した要素
- 前景の色の画素が、PNG の領域にない
- CSS で appearance を none にしていないボタンなど、計算した appearance が none でない要素

指摘の kind の一覧は、docs/waiso-auth/design/checks.md の検査ごとの「指摘」の表にある。

### 検査が使うツール

検査は、外部のライブラリーを使うスクリプト（src/WAISO-harness/waiso_for_design/jobs）を、uv の一時的な環境で実行する。版は、runner.py の PINS で固定する。

| ツール | 版 | 使う検査 | 入れ方 |
|---|---|---|---|
| Playwright for Python（Chromium を含む） | 1.65.2 | contrast、spacing、target | Chromium は、次のコマンドで入れる。<br>`uv run --with playwright==1.65.2 python -m playwright install chromium` |
| axe-core | 4.14.1 | contrast、spacing、target | `npm exec --package=axe-core@4.14.1` が、初めの実行で取得する |
| colour-science | 0.4.7 | contrast、color-difference | uv のキャッシュ |
| Pillow | 13.0.0 | contrast（PNG） | uv のキャッシュ |
| soundfile | 0.14.0 | loudness、true-peak | uv のキャッシュ |
| pyebur128 | 0.1.1 | loudness、true-peak | uv のキャッシュ |

tokens-syntax と report-items は、ハーネスの Python で JSON と YAML を読む。

## 評定の規則と判定者

判定者の記号は、スキル waiso-auth の「規則の状態と判定者」の表による。P はプログラムの検査、L はエディター、H は人間である。LH は、成果物によって L か H になる判定者である。

8 個の検査の規則の判定者は P である。美しさ、分かりやすさ、色の調和を判定する規則は、規則の表の「判定者」の列に LH と書く（docs/waiso-auth/design/formalization.md の「判定者」）。規則の版 1 を書くライターは、LH に理由を添える。人間は、判定者の列の値 LH を承認する。

判定者が LH の規則は、人間とエディターの両方が評定する（決定 41）。成果物ごとの判定者は、次のとおりである。

| 成果物 | 人間の評定 | 判定者 | 判定の値 |
|---|---|---|---|
| 途中の成果物 | ない | L（エディター） | エディターの最新の評定 |
| 途中の成果物 | ある | H（人間） | 人間の評定 |
| 最終成果物 | ある | H（人間） | 人間の評定 |
| 最終成果物 | ない | H（人間） | 人の確認 |

成果物の表で、ある成果物の行が目標にする成熟度が Final のとき、その成果物を最終成果物と呼ぶ。

1. 途中の成果物では、ライターが、成果物のファイルで `waso_review` を受ける。エディターが、LH の規則を評定する。
2. 人間は、管理 GUI の「評定」のビューで、成果物のパスを入れ、規則ごとに合格か違反を評定する。理由は任意である。
3. 評定は、成果物の SHA-256 に結び付く。成果物を書き換えると、前の評定は使われない。
4. エディターの評定が違反で、規則の水準が無料以上のとき、所見は不適合になり、差戻しになる。

提供の繰り返しで、成果物の集合が最終成果物を含むとき、工程は人間の評定がそろうまで待つ。成果物の集合が途中の成果物だけのとき、工程は人間の評定を待たない。ライターは評価に加わらない。繰り返しの上限の初めの値は、4 回である（仮説）。4 回目でも差戻しの所見が残るときは、成果物と所見を人間に出す。

## 工程

1. `waso_organize_plan(root, model="waiso-design")` で、プロジェクトを Design の工程の表に登録する。
2. docs/waiso-auth/design/process.md の「成果物の表」で、各成果物を出すレビューと、求める成熟度を読む。
3. 成果物の状態を、スキル waiso-auth の「工程とレビュー」の手順で進める。

レビューごとに完了する活動は、ISO 9241-210 の箇条 7 の活動である。

| レビュー | 完了する活動 |
|---|---|
| SRR | 7.2 利用の状況の理解と明示、7.3 ユーザーの要求の明示 |
| PDR | 7.4 設計の解の作成（構想） |
| CDR | 7.4 設計の解の作成（具体化） |
| QR | 7.5 設計の評価 |
| AR、ORR | なし |

成果物の表は 21 行である。11 行は、PCB の表と CAD の表に共通の成果物である。10 行は、Design の成果物である。

| 記号 | 成果物 |
|---|---|
| CTX | 利用の状況の記述（qmd） |
| URQ | ユーザーの要求（qmd） |
| TOK | トークン（.tokens.json） |
| STY | スタイルシート（CSS） |
| SCR | 画面（HTML） |
| VEC | ベクター画像（SVG） |
| IMG | ラスター画像（PNG） |
| SND | 音声（WAV） |
| CHK | 検査の結果の記録 |
| EVR | 評価の報告書（qmd） |

### 再実行

評価の結果で前の活動に戻ったときは、戻った活動を完了するレビューから後を、全て再実行する（決定 39）。

1. 人間が、管理 GUI の「再実行」のビューで、プロジェクトのルートと、戻る活動を選択する。活動は、7.2、7.3、7.4 構想、7.4 具体化、7.5 のどれかである。
2. 管理システムは、その活動を完了するレビューから後のレビューで出す、承認済みの成果物を「要更新」に戻す。
3. ライターは、「要更新」の成果物を修正し、もう一度審査を受ける。

同じ操作は、API の POST /api/waiso-for-design/redo に {"root": プロジェクトのルート, "activity": 活動} を送っても行える。結果の reopened は、戻した成果物の記号の列である。
