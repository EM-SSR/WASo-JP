# 報告：通知を設定する画面のデザインを WAISO-Auth で審査した例

このファイルは、WAISO-Auth で Design の分野の成果物を審査した例を説明する。WAISO-Auth は、成果物を承認済みの規則で審査する仕組みである（.claude/skills/waiso-auth/SKILL.md）。この審査は、成果物を認証官へ出す前の段階で行う。この例では、ライターの例-1 が、スマートフォンのアプリで通知を設定する画面を 1 個デザインし、工程をシステム要求レビュー（SRR）から詳細設計レビュー（CDR）まで進める。

この例の目的は、Design のハーネスが、工程の登録から検査とレビューまで動くかを確認することである。確認には、次のものを使った。

- 工程の表への登録（`waso_organize_plan`、モデル waiso-design）
- 成果物の登録（`waso_organize_deliverable`）
- 審査（`waiso_check`）と、Design の 8 個の検査の関数
- エディターのレビュー（`waso_review`）

結果は、次のとおりである。

- 成果物の表のうち、CDR までに成熟度を求める行は 19 行である。ライターは、18 行の成果物を作った。
- 残りの 1 行は、システムの構造と参照指定の表（ARCH）である。ライターは、この行を除外にした。
- Quarto Markdown（qmd）で書いた 11 個のドキュメントには、`waiso_check` が差戻しの所見を出さなかった。
- デザインの 6 個の成果物には、`waiso_check` が当てる承認済みの規則がまだない。6 個の成果物は、「成果物の一覧と審査の結果」の節の表にある。
- ライターは、この 6 個を、ハーネスの検査の関数を直接呼んで検査した。全ての検査で、違反の行は 0 行であった。

CDR を通るかは、人間が成果物を承認した後に決まる。

## パスと略語

このファイルのパスは、examples/waiso-auth/design/ からの相対パスである。ただし、次の文字列で始まるパスは、WASo-JP のリポジトリーのルートからの相対パスである。

- docs/waiso
- docs/waiso-auth
- .claude/
- src/

| 略語 | 元の用語 |
|---|---|
| SRR、PDR、CDR | システム要求レビュー（System Requirements Review）、基本設計レビュー（Preliminary Design Review）、詳細設計レビュー（Critical Design Review） |
| WAISO | 規格に沿って設計するハーネスの名前（docs/waiso/README.md）。ハーネスは、エージェントに作業の手順と道具を与える仕組みである |
| SVG、CSS | ベクター画像の形式（Scalable Vector Graphics）、スタイルシートの言語（Cascading Style Sheets） |
| PNG、WAV | ラスター画像の形式（Portable Network Graphics）、音声のファイルの形式（Waveform Audio File Format） |
| qmd | Quarto が読む Markdown のファイルの形式（Quarto Markdown） |
| GUI、API | 画面で操作するユーザーインターフェース（Graphical User Interface）、プログラムから管理システムを呼ぶ口（Application Programming Interface） |
| LH | 判定者の記号。成果物によって、エディター（L）か人間（H）が判定する |
| LUFS | フルスケールを基準にしたラウドネスの単位（Loudness Units relative to Full Scale） |
| SHA-256 | ファイルの内容から 256 ビットの値を求める関数の名前（Secure Hash Algorithm 2 の 256 ビット版） |

成果物の記号（CTX、URQ など）は、docs/waiso-auth/design/process.md の成果物の表で定めた。

## 画面のデザイン

画面は、次の部品を持つ。

- 通知の種類ごとのスイッチ 3 個
- 通知の音を選ぶ欄
- 音を試すボタン
- 保存するボタン

画面は、幅 390 CSS ピクセル（px）のビューポートに合わせた。

![通知を設定する画面](images/notification-settings.png)

色は、白を地にし、主な操作の色を青（#1d4e9e）にした。文字のコントラスト比は、全て 7 以上である。通知の音は、2 個の音を重ねた 1.2 秒のチャイムである。統合したラウドネスは −23.00 LUFS である。

## 成果物の一覧と審査の結果

エージェントは、このプロジェクトを、`waso_organize_plan(root="examples/waiso-auth/design", model="waiso-design")` で工程の表に登録した。

次の表は、CDR までに成熟度を求める 19 行の成果物である。基になるファイルは、`waso_organize_deliverable` の traces に指定したファイルである。

| 記号 | パス | 基になるファイル | CDR で求める成熟度 | 状態 |
|---|---|---|---|---|
| CTX | docs/ctx.qmd | — | Updated | レビュー中 |
| URQ | docs/urq.qmd | docs/ctx.qmd | Updated | レビュー中 |
| SYRS | docs/urq.qmd | docs/ctx.qmd | Updated | レビュー中 |
| SDP | docs/sdp.qmd | docs/urq.qmd | Updated | レビュー中 |
| REVP | docs/revp.qmd | docs/sdp.qmd | Updated（PDR で求める値） | レビュー中 |
| VERP | docs/verp.qmd | docs/urq.qmd | Updated | レビュー中 |
| VERR | docs/verr.qmd | docs/verp.qmd、chk-cdr.qmd | Preliminary | レビュー中 |
| DOCL | docs/docl.qmd | — | Baseline | レビュー中 |
| HDR | docs/hdr.qmd | — | Baseline | レビュー中 |
| ARCH | — | — | Updated | 除外 |
| TOK | tokens/base.tokens.json | docs/urq.qmd | Baseline | レビュー中 |
| STY | styles/settings.css | tokens/base.tokens.json | Baseline | レビュー中 |
| SCR | screens/notification-settings.html | styles/settings.css、images/bell.svg、sounds/notify.wav | Baseline | レビュー中 |
| VEC | images/bell.svg | tokens/base.tokens.json | Baseline | レビュー中 |
| IMG | images/notification-settings.png | screens/notification-settings.html、styles/settings.css、images/bell.svg、scripts/make_png.py | Baseline | レビュー中 |
| SND | sounds/notify.wav | scripts/make_sound.py | Baseline | レビュー中 |
| CHK | chk-cdr.qmd | 6 個のデザインの成果物 | Baseline | レビュー中 |
| EVR | evr.qmd | docs/ctx.qmd、docs/urq.qmd、chk-cdr.qmd | Preliminary | レビュー中 |
| USRD | docs/usrd.qmd | docs/urq.qmd | Preliminary | レビュー中 |

ARCH は、除外にした。画面 1 個のデザインには、国際電気標準会議の規格 IEC 81346 の参照指定を付けるシステム要素がないからである。成果物の表は、受入れの計画（ACCP）と保守の計画（MNTP）に、CDR までのレビューで成熟度を求めない。そのため、ライターは、この 2 個を「未着手」のままにした。

URQ と SYRS は、同じファイル docs/urq.qmd である。画面 1 個のデザインでは、ユーザーの要求と、画面に求める要求が同じになるからである。docs/urq.qmd の type は「ユーザーの要求、要求仕様、ドキュメント」である。

評価の報告書（evr.qmd）と検査の結果の記録（chk-cdr.qmd）は、examples/waiso-auth/design/ の直下に置いた。ハーネスの検査は、成果物のディレクトリーから親のディレクトリーへ順にたどり、この 2 種類の qmd を探すからである。

### waiso_check の結果

| パス | target | 差戻し | 注意 | 提出 |
|---|---|---|---|---|
| docs/ctx.qmd | ドキュメント | 0 | 0 | できる |
| docs/urq.qmd | 要求仕様 | 0 | 0 | できる |
| docs/urq.qmd | ドキュメント | 0 | 0 | できる |
| docs/sdp.qmd | ドキュメント | 0 | 0 | できる |
| docs/revp.qmd | ドキュメント | 0 | 0 | できる |
| docs/verp.qmd | ドキュメント | 0 | 0 | できる |
| docs/verr.qmd | ドキュメント | 0 | 0 | できる |
| docs/usrd.qmd | ドキュメント | 0 | 0 | できる |
| docs/docl.qmd | ドキュメント | 0 | 0 | できる |
| docs/hdr.qmd | ドキュメント | 0 | 0 | できる |
| evr.qmd | 評価の報告書 | 0 | 0 | できる |
| chk-cdr.qmd | 検査の結果の記録 | 0 | 0 | できる |
| tokens/base.tokens.json | トークン | — | — | 承認した規則はまだない |
| styles/settings.css | スタイルシート | — | — | 承認した規則はまだない |
| screens/notification-settings.html | 画面 | — | — | 承認した規則はまだない |
| images/bell.svg | ベクター画像 | — | — | 承認した規則はまだない |
| images/notification-settings.png | ラスター画像 | — | — | 承認した規則はまだない |
| sounds/notify.wav | 音声 | — | — | 承認した規則はまだない |

docs/urq.qmd の最初の審査では、規則 WD-24 の差戻しが 2 件あった。REQ-4 と REQ-14 の文に、弱い語「全て」があった。2 件とも直した。

### 検査の関数の結果

Design の規則（docs/waiso/rules/design-*.md）は、別のライターが書いている。規則が承認されるまで、`waiso_check` は Design の検査を当てない。そこで、ハーネスの検査の関数（src/WAISO-harness/waiso_for_design/checks/）を Python から直接呼び、docs/waiso-auth/design/checks.md のしきい値で検査した。全ての検査で、違反の行は 0 行であった。値は、検査の結果の記録（chk-cdr.qmd）にある。

検査の途中で、次の 1 件を直した。

| 検査 | 最初の結果 | 直した点 |
|---|---|---|
| contrast（スタイルシートと画面） | 音を選ぶ欄の文字が、needs-review（人の確認）になった。axe-core の messageKey は bgImage であった | 山形の記号を、select 要素の背景の画像から、外側の span 要素の疑似要素に移した |

### エディターのレビューの結果

ライターは、`waso_review` で、次の 8 回のレビューを受けた。どのレビューも、4 回目の回の後に「確認待ち」で止まった。ライターは、4 回目の回の指摘も全て直した。

| レビュー | 対象 | 状態 | 反論 |
|---|---|---|---|
| 243 | トークン、スタイルシート、画面、SVG、PNG、WAV | 確認待ち | 0 件 |
| 248 | 243 と同じ成果物と tokens/README.md | 確認待ち | 1 件（認められた） |
| 261 | docs/ctx.qmd、docs/urq.qmd | 確認待ち | 1 件（認められた） |
| 268 | docs/sdp.qmd、docs/revp.qmd、docs/verp.qmd | 確認待ち | 0 件 |
| 271 | docs/verr.qmd、docs/usrd.qmd、docs/docl.qmd、docs/README.md | 確認待ち | 1 件（認められた） |
| 274 | evr.qmd、chk-cdr.qmd、docs/hdr.qmd、README.md | 確認待ち | 0 件 |
| 278 | styles/、screens/、images/、sounds/、scripts/ の README.md と、scripts/ の 2 個の Python | 確認待ち | 0 件 |
| 282 | 248 と同じファイル | 確認待ち | 0 件 |

3 件の反論は、全てディレクトリーの深さ（規則 G-3）の指摘への反論である。ジャッジは、パスを examples/waiso-auth/design/ から数えると docs/ と tokens/ は 1 段なので、基準の中にあると判定した。

## 承認とレビューを通る条件

成果物の状態を「承認」にするのは人間である。人間は、各成果物を「CDR で求める成熟度」の列の値で承認する。承認するときは、`waso_organize_deliverable(root="examples/waiso-auth/design", code=記号, state="承認", maturity=成熟度)` を使う。

レビュー $k$ を通る条件は、docs/waiso-auth/formalization/review.md の「レビューを通る条件」の式である。review.md の式は、記録の手順の段階を求める項 $\nu(\delta, k)$ を持つ。Design の成果物では、この項が全て 0 なので、次の式では項を除いた。$\mathrm{hum}(\delta)$ は、最終成果物でない成果物では、常に真である。最終成果物では、人間が判定する全ての規則に人間の評定があるときに、真になる。CDR までの成果物に最終成果物はないので、$\mathrm{hum}(\delta)$ は全て真である。

```math
\mathrm{pass}_{\mathrm{Design}}(k) \iff \forall \delta \in \Delta_{\mathrm{Design}} :\ \mu^{*}(\delta, k) \text{ がある} \Rightarrow
\bigl(\sigma(\delta) = \text{承認} \land \hat\mu(\delta) \ge \mu^{*}(\delta, k) \land \mathrm{submit}(\delta) \land \mathrm{hum}(\delta)\bigr) \lor \sigma(\delta) = \text{除外}
```

条件は、次の手順で確認する。

1. `waso_organize_state(root="examples/waiso-auth/design")` を呼び、各行の状態と成熟度を読む。
2. 管理システムの API の /api/waiso-auth/gates?root=examples/waiso-auth/design で、レビューごとの passed の値を読む。

## 人間に求める判断

次の判断は、人間が行う。ライターは、`waiso_request` で依頼していない。

| 判断 | 中身 |
|---|---|
| 成果物の承認 | 18 行の成果物を、「CDR で求める成熟度」の値で承認する |
| 成熟度の扱い | 版 A を成熟度 Updated で承認してよいかを決める。成果物の表は、CTX、URQ、SYRS、SDP、VERP に CDR で Updated を求め、REVP に PDR で Updated を求める。Updated は、Baseline で承認した後に、承認した変更を反映した版を表す。しかし、これらのドキュメントは版 A だけで、Baseline で承認した版を持たない。人間は、次のどちらかを選ぶ。<br>・版 A を Baseline で承認し、変更の後の版を Updated で承認する<br>・版 A を CDR の値の Updated でまとめて承認する |
| ARCH の除外 | 除外の理由を承認する |
| Design の規則の承認 | docs/waiso/rules/design-*.md の規則を承認する。承認の後に、メインエージェントが全ての成果物を審査し直す |
| 見た目と聞こえ方の評定 | 判定者が LH の規則（美しさ、分かりやすさ、色の調和）を、管理 GUI の「評定」のビューで評定する |
| 色差のしきい値 | トークンに書いたしきい値（deltaE00-distinct が 10、deltaE00-match が 2）を確認する（決定 42） |

## 作り直す手順

音声と PNG は、scripts/ の Python で作った。手順は、scripts/README.md にある。作り直したファイルの内容が変わると、SHA-256 も変わる。そのため、作り直した後は、evr.qmd の欄 targets の SHA-256 を書き直し、検査し直す。承認した後に作り直した成果物は、「要更新」になる。

## ディレクトリーの中身

| パス | 中身 |
|---|---|
| README.md | このファイル |
| evr.qmd | 評価の報告書（EVR） |
| chk-cdr.qmd | 検査の結果の記録（CHK） |
| docs/ | qmd のドキュメント。一覧は docs/README.md にある |
| tokens/ | デザイントークン（tokens/README.md） |
| styles/ | スタイルシート（styles/README.md） |
| screens/ | 画面のファイル（screens/README.md） |
| images/ | SVG と PNG（images/README.md） |
| sounds/ | 通知の音（sounds/README.md） |
| scripts/ | 音声と PNG を作るスクリプト（scripts/README.md） |
