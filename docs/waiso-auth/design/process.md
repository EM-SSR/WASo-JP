# Design の工程と成果物の表

## 範囲

waiso-for-design は、デザインを規格に沿って審査し、提供するプロファイルである（[README.md](README.md)）。この表は、Design の成果物と、各レビューで成果物に求める成熟度を規定する（[formalization.md](formalization.md)「工程と成果物」）。WASo-JP harness の管理システムは、この表を参照し、工程のモデル waiso-design に登録する。そして、各成果物が各レビューを通れるかを判定する。読み手は、成果物を作成するエージェントと、工程を実行する人間である。

表の形は、PCB（プリント基板）の表（[pcb/process.md](../pcb/process.md)）と CAD の表（[cad/process.md](../cad/process.md)）と同じである。表は 21 行からなる。

- 11 行は、PCB と CAD の表と同じ成果物である。
- 10 行は、Design の成果物である（formalization.md「工程と成果物」）。このうち、CHK の記号は CAD の表にもある。Design の CHK は、[checks.md](checks.md) の 8 個の検査の結果の記録である。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization.md](formalization.md) | 工程とレビューの対応 $\kappa_{\text{Design}}$ と、再実行するレビューの式 |
| [pcb/process.md](../pcb/process.md)、[cad/process.md](../cad/process.md) | 共通の 11 行の理由と、略語 |
| [decisions.md](../decisions.md) | ユーザーの決定。「決定 N」と記載する |
| [design-standards](../survey/design-standards.md) | 規格の版と、ISO 9241-210 の活動の調査 |
| [README.md](README.md) | このディレクトリーのファイルの一覧 |
| [29148 の目次](../../sources/standards/process/iso-iec-ieee/iso-iec-ieee-2018-29148-requirements-engineering-contents.md) | ISO/IEC/IEEE 29148 の箇条の番号と題名 |

## 表の読み方

### 列

表の 1 行は、情報項目 1 個に該当する。「15289 の型」の列は、ISO/IEC/IEEE 15289 の汎用の型である。「15288 の工程」の列は、その成果物を作成する ISO/IEC/IEEE 15288 の工程である。SRR から ORR までの 6 列は、そのレビューで求める成熟度である。「なし」は、そのレビューで新しい成熟度を求めないことを表す。管理システムは、前のレビューで求めた成熟度を、後のレビューにも引き継ぐ。

### レビュー

レビューの列は、PCB と CAD の表と同じく、ECSS-E-ST-40C の表 A-1 の列である（[decisions.md](../decisions.md) の決定 39）。SRR から QR までの各レビューで完了する活動は、ISO 9241-210 の箇条 7 の活動である。AR と ORR で完了する活動はない。対応は formalization.md の $\kappa_{\text{Design}}$ の式による。ECSS-M-ST-10 は参照していないので、次の表の「決定すること」は、知識で記載した。

| 略語 | 名前 | 完了する活動（ISO 9241-210 の箇条） | 決定すること |
|---|---|---|---|
| SRR | システム要求レビュー | 7.2 利用の状況の理解と明示、7.3 ユーザーの要求の明示 | 次のことを決定する。<br>・利用の状況の記述とユーザーの要求を固定する<br>・要求仕様を固定する<br>・開発の計画、レビューの計画、作成するドキュメントの一覧を決定する |
| PDR | 基本設計レビュー | 7.4 設計の解の作成（構想） | トークンの初版と画面の試作から、デザインの構想を決定する |
| CDR | 詳細設計レビュー | 7.4 設計の解の作成（具体化） | トークン、スタイルシート、画面、ベクター画像、ラスター画像、音声を固定する |
| QR | 適格性確認レビュー | 7.5 設計の評価 | 評価の報告書から、デザインがユーザーの要求を満たすかを決定する |
| AR | 受入れレビュー | なし | 引き渡すデザインの版と、その評価から、受け入れるかを決定する |
| ORR | 運用準備レビュー | なし | 取扱説明書と保守の計画がそろい、運用を始められるかを決定する |

評価の結果で前の活動に戻ったときは、戻った活動を完了するレビューから後を、全て再実行する（決定 39）。式は、formalization.md の $\mathrm{redo}(p)$ である。

### 成熟度

成熟度の値は、PCB と CAD の表と同じで、NASA SP-2016-6105 の表 3.0-1 から取った。表 3.0-1 の Update は、この表では Updated と記載する。下の行ほど進んでいる。

| 成熟度 | 意味 |
|---|---|
| Initial | 最初の版。項目の見出しと、分かっている値だけを記載する |
| Preliminary | 予備の版。全ての項目に案があるが、レビューで固定していない |
| Baseline | レビューで承認して固定した版。この後の変更は、構成管理に従って行う |
| Updated | Baseline の後に、承認した変更を反映した版 |
| Final | 最終の版。これより後の変更を見込まない |

「15289 の型」の列の値が記録である行は、作成した後に内容を変えない（規則 WD-17。[document-items.md](../../waiso/rules/document-items.md)）。そのため、記録の行の成熟度は、Baseline と「なし」だけで記載する。Baseline を記載した列は、そのレビューのために、新しい版の記録を作成することを表す。新しい版は別のファイルとして作成し、前の版のファイルは変えない。新しい版のパスを成果物に登録すると、organize の P-4 により、行の状態は「要更新」になる。行は、新しい版を承認するまで、レビューを通らない。記録の traces には、記録の対象の成果物を登録する。対象が変わったときも、P-4 により、記録の行は「要更新」になる。

### 根拠の水準

「根拠」の列は、「規格 箇条（水準）」の形で記載する。水準は次の三つである。

- 本文：規格の本文を参照して確認した。次の資料は、本文が無料で公開されている。
  - ECSS-E-ST-40C Rev.1
  - NASA SP-2016-6105 Rev2
  - WCAG 2.2
  - ITU-R BS.1770-5
  - EBU R 128（版 5.0）
  - DTCG の Format Module 2025.10 と Color Module 2025.10

  以下では、ECSS と NASA の 2 本の版の記号を省いて記載する。
- 無料：無料で入手した目次を参照し、箇条の番号と題名を確認した。
- 知識：本文と目次を参照せず、知識で決定した。

この表の水準は、行の成果物と箇条の対応を確認した資料を表す。規則の表（[docs/waiso/rules](../../waiso/rules/README.md)）の水準は、規則の内容を確認した資料を表す。そのため、同じ箇条の水準が、二つの表で違うことがある。例えば、ISO/IEC/IEEE 15289 の箇条 9.2 の題名は、目次で Record -- Generic content と確認できる。そこで、この表では、記録の行の根拠を無料にした。規則 WD-16 は、記録が有する項目を規定する。項目は目次にないので、WD-16 の水準は知識である。

ISO 9241-210 の箇条の名前は、ドイツ規格協会（DIN）が公開した目次で確認した（[design-standards](../survey/design-standards.md)「プロファイル $\Pi_{\text{Design}}$ の候補」）。ISO/IEC/IEEE 29148 の箇条 9.4 の目次は、[29148 の目次](../../sources/standards/process/iso-iec-ieee/iso-iec-ieee-2018-29148-requirements-engineering-contents.md)で参照した。SVG 2 は要旨だけを参照した。そのため、SVG 2 の根拠には「全体」と記載し、水準を知識にした。15289 の箇条 8.3 は、15288 の工程を情報項目に対応付ける表である。この表の書き手は、15289 の箇条 8.3 の表の内容をまだ参照していない。PCB と CAD の表の書き手も同じである。そのため、どの行も「ISO/IEC/IEEE 15289 8.3（知識）」を根拠に含む。

## 略語

次の略語の元の用語は、PCB の表と CAD の表の「略語」にある。

- SRR から ORR までのレビュー
- ISO、IEC、IEEE
- ECSS、NASA

この表で追加する略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| W3C | ウェブの標準を作成する団体（World Wide Web Consortium） |
| WCAG | W3C のウェブコンテンツのアクセシビリティー指針（Web Content Accessibility Guidelines）|
| DTCG | W3C の Design Tokens Community Group |
| ITU、EBU | 国際電気通信連合（International Telecommunication Union）、欧州放送連合（European Broadcasting Union） |
| SVG | ベクター画像の形式（Scalable Vector Graphics） |
| CSS | スタイルシートの言語（Cascading Style Sheets） |
| HTML | ウェブページの記述言語（HyperText Markup Language） |
| PNG | ラスター画像の形式（Portable Network Graphics） |
| WAV | 音声のファイルの形式（Waveform Audio File Format） |
| qmd | ドキュメントの処理系 Quarto が参照する Markdown のファイルの形式 |

## 成果物の表

| 記号 | 成果物 | 15289 の型 | 15288 の工程 | SRR | PDR | CDR | QR | AR | ORR | 根拠 |
|---|---|---|---|---|---|---|---|---|---|---|
| CTX | 利用の状況の記述（qmd） | 記述 | 利害関係者のニーズと要求の定義 | Baseline | Updated | Updated | Final | なし | なし | ISO 9241-210 7.2（無料）、ISO/IEC/IEEE 29148 9.4.5（無料）、ISO/IEC/IEEE 29148 9.4.17（無料）、ISO/IEC/IEEE 15289 10.35（無料）、ISO/IEC/IEEE 15288 6.4.2（無料）、ISO/IEC/IEEE 15289 8.3（知識） |
| URQ | ユーザーの要求（qmd） | 仕様 | 利害関係者のニーズと要求の定義 | Baseline | Updated | Updated | Final | なし | なし | ISO 9241-210 7.3（無料）、ISO/IEC/IEEE 29148 9.4（無料）、ISO/IEC/IEEE 29148 9.4.15（無料）、ISO/IEC/IEEE 15289 7.8（無料）、ISO/IEC/IEEE 15288 6.4.2（無料）、ISO/IEC/IEEE 15289 8.3（知識） |
| SYRS | 要求仕様 | 仕様 | システム要求の定義 | Baseline | Updated | Updated | Final | なし | なし | ISO/IEC/IEEE 29148 9.5（無料）、ISO/IEC/IEEE 29148 5.2.5（無料）、ISO/IEC/IEEE 15289 10.60（無料）、ISO/IEC/IEEE 15288 6.4.3（無料）、ISO/IEC/IEEE 15289 8.3（知識）、NASA SP-2016-6105 表 3.0-1（本文） |
| SDP | 開発の計画 | 計画 | プロジェクトの計画 | Baseline | Updated | Updated | なし | なし | なし | ISO/IEC/IEEE 15289 10.16（無料）、ISO/IEC/IEEE 15288 6.3.1（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ECSS-E-ST-40C 表 A-1（本文）、NASA SP-2016-6105 表 3.0-1（本文） |
| REVP | レビューの計画 | 計画 | プロジェクトの評価と制御 | Baseline | Updated | なし | なし | なし | なし | ISO/IEC/IEEE 15289 7.3（無料）、ISO/IEC/IEEE 15288 6.3.2（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ECSS-E-ST-40C 表 A-1（本文） |
| VERP | 検証の計画 | 計画 | 検証 | Preliminary | Baseline | Updated | なし | なし | なし | ISO/IEC/IEEE 15289 10.72（無料）、ISO/IEC/IEEE 15288 6.4.9（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ECSS-E-ST-40C 表 A-1（本文）、NASA SP-2016-6105 表 3.0-1（本文） |
| ARCH | システムの構造と参照指定の表 | 記述 | システムのアーキテクチャーの定義 | なし | Baseline | Updated | なし | なし | なし | ISO/IEC/IEEE 15289 10.58（無料）、ISO/IEC/IEEE 15288 6.4.4（無料）、ISO/IEC/IEEE 15289 8.3（知識）、IEC 81346-1 5（無料）、IEC 81346-1 6（無料）、IEC 81346-2 4（無料）、IEC 81346-2 5（無料）、NASA SP-2016-6105 表 3.0-1（本文） |
| TOK | トークン（.tokens.json） | 記述 | 設計の定義 | なし | Preliminary | Baseline | Updated | Final | なし | ISO/IEC/IEEE 15289 10.15（無料）、ISO/IEC/IEEE 15288 6.4.5（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ISO 9241-210 7.4（無料）、DTCG Format Module 2025.10 全体（本文）、DTCG Color Module 2025.10 全体（本文）、WCAG 2.2 1.4.3（本文）、WCAG 2.2 1.4.11（本文）、NASA SP-2016-6105 表 3.0-1（本文） |
| STY | スタイルシート（CSS） | 記述 | 設計の定義 | なし | Preliminary | Baseline | Updated | Final | なし | ISO/IEC/IEEE 15289 10.15（無料）、ISO/IEC/IEEE 15288 6.4.5（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ISO 9241-210 7.4（無料）、WCAG 2.2 1.4.3（本文）、WCAG 2.2 1.4.12（本文）、NASA SP-2016-6105 表 3.0-1（本文） |
| SCR | 画面（HTML） | 記述 | 設計の定義 | なし | Preliminary | Baseline | Updated | Final | なし | ISO/IEC/IEEE 15289 10.15（無料）、ISO/IEC/IEEE 15288 6.4.5（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ISO 9241-210 7.4（無料）、WCAG 2.2 1.4.3（本文）、WCAG 2.2 1.4.6（本文）、WCAG 2.2 1.4.11（本文）、WCAG 2.2 1.4.12（本文）、WCAG 2.2 2.5.8（本文）、NASA SP-2016-6105 表 3.0-1（本文） |
| VEC | ベクター画像（SVG） | 記述 | 設計の定義 | なし | なし | Baseline | Updated | Final | なし | ISO/IEC/IEEE 15289 10.15（無料）、ISO/IEC/IEEE 15288 6.4.5（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ISO 9241-210 7.4（無料）、SVG 2 全体（知識）、WCAG 2.2 1.4.3（本文）、WCAG 2.2 1.4.11（本文） |
| IMG | ラスター画像（PNG） | 記述 | 設計の定義 | なし | なし | Baseline | Updated | Final | なし | ISO/IEC/IEEE 15289 10.15（無料）、ISO/IEC/IEEE 15288 6.4.5（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ISO 9241-210 7.4（無料）、WCAG 2.2 1.4.3（本文）、WCAG 2.2 1.4.11（本文） |
| SND | 音声（WAV） | 記述 | 設計の定義 | なし | なし | Baseline | Updated | Final | なし | ISO/IEC/IEEE 15289 10.15（無料）、ISO/IEC/IEEE 15288 6.4.5（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ISO 9241-210 7.4（無料）、ITU-R BS.1770-5 全体（本文）、EBU R 128 h）（本文）、EBU R 128 m）（本文） |
| CHK | 検査の結果の記録 | 記録 | 検証 | なし | Baseline | Baseline | Baseline | Baseline | なし | ISO/IEC/IEEE 15289 9.2（無料）、ISO/IEC/IEEE 15288 6.4.9（無料）、ISO/IEC/IEEE 15289 8.3（知識） |
| EVR | 評価の報告書（qmd） | 報告 | 妥当性確認 | なし | Initial | Preliminary | Baseline | Updated | Final | ISO 9241-210 7.5（無料）、ISO/IEC/IEEE 15289 10.17（無料）、ISO/IEC/IEEE 15289 7.6（無料）、ISO/IEC/IEEE 15288 6.4.11（無料）、ISO/IEC/IEEE 15289 8.3（知識） |
| VERR | 検証の報告 | 報告 | 検証 | Initial | Preliminary | Preliminary | Baseline | Updated | Final | ISO/IEC/IEEE 15289 10.74（無料）、ISO/IEC/IEEE 15288 6.4.9（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ECSS-E-ST-40C 表 A-1（本文）、NASA SP-2016-6105 表 3.0-1（本文） |
| ACCP | 受入れの計画 | 計画 | 移行 | なし | なし | なし | Baseline | Final | なし | ISO/IEC/IEEE 15289 10.2（無料）、ISO/IEC/IEEE 15288 6.4.10（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ECSS-E-ST-40C 表 A-1（本文） |
| USRD | 取扱説明書 | 記述 | 運用 | なし | なし | Preliminary | Baseline | Updated | Final | ISO/IEC/IEEE 15289 10.67（無料）、ISO/IEC/IEEE 15288 6.4.12（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ECSS-E-ST-40C 表 A-1（本文）、NASA SP-2016-6105 表 3.0-1（本文） |
| MNTP | 保守の計画 | 計画 | 保守 | なし | なし | なし | Preliminary | Baseline | Final | ISO/IEC/IEEE 15289 10.31（無料）、ISO/IEC/IEEE 15288 6.4.13（無料）、ISO/IEC/IEEE 15289 8.3（知識）、ECSS-E-ST-40C 表 A-1（本文） |
| DOCL | ドキュメントの一覧 | 記録 | 情報管理 | Baseline | Baseline | Baseline | Baseline | Baseline | なし | ISO 29845 4.7.2（無料）、ISO/IEC/IEEE 15289 6.4（無料）、ISO/IEC/IEEE 15289 9.2（無料）、ISO/IEC/IEEE 15288 6.3.6（無料）、ISO/IEC/IEEE 15289 8.3（知識） |
| HDR | 各ドキュメントのヘッダー | 記録 | 情報管理 | Baseline | Baseline | Baseline | Baseline | Baseline | なし | ISO 7200 5（無料）、ISO 7200 5.3.8（無料）、ISO/IEC/IEEE 15289 9.2（無料）、ISO/IEC/IEEE 15288 6.3.6（無料）、ISO/IEC/IEEE 15289 8.3（知識） |

## レビューと成熟度を選択した理由

次の行の値と根拠は、PCB と CAD の表と同じである。理由と、要求の内容と本文で確認する点は、PCB の表で同じ記号を有する行にある。

- SYRS、SDP、REVP、VERP
- ARCH
- VERR、ACCP
- USRD、MNTP
- DOCL

ほかの行の理由を、次の表に記載する。規格は番号だけで記載する。例えば、9241-210 は ISO 9241-210 を、15289 は ISO/IEC/IEEE 15289 を指す。

| 記号 | 選択した理由 | 要求の内容と本文で確認する点 |
|---|---|---|
| CTX | 9241-210 の 7.2 は、SRR で完了する活動である。そのため、SRR で Baseline にした。9241-210 の 5.5 は、工程を繰り返す原則を挙げる。PDR と CDR では、構想と具体化の評価で分かった利用の状況を追加した版を Updated にする。QR では、評価を完了した版を Final にした。15289 には利用の状況の記述の項目がないので、運用の概念（10.35）を根拠にした。29148 の 9.4.5 は利害関係者を、9.4.17 は運用のシナリオを扱う | 値は全て知識で決定した。9241-210 の 7.2 の項目と、15289 の 10.35 の項目の対応 |
| URQ | 9241-210 の 7.3 は、SRR で完了する活動である。値は、要求仕様（SYRS）と同じにした。15289 には利害関係者の要求の項目がないので、型は箇条 7.8 の仕様にした。29148 の 9.4 は利害関係者の要求仕様を、9.4.15 はユーザーの要求を扱う | 値は全て知識で決定した。9241-210 の 7.3 の項目と、29148 の 9.4.15 の項目の対応 |
| TOK、STY、SCR | [design-standards](../survey/design-standards.md)「プロファイル $\Pi_{\text{Design}}$ の候補」は、PDR の成果物にトークンの初版と画面の試作を挙げる。画面の試作は、スタイルシートを使用する。そのため、3 行を PDR で Preliminary にした。NASA の表 3.0-1 は、設計の解を PDR で Preliminary、CDR で Baseline にする。QR と AR の値は、CAD の表の 3D モデルの行と同じ決定の方法である。QR では、CDR の後の変更を反映した版を Updated にした。AR では、引き渡す版を Final にした | QR と AR の値は知識で決定した |
| VEC、IMG、SND | design-standards の同じ節は、ベクター画像と音声を CDR の成果物に挙げる。ラスター画像は、多くの場合、ライターがベクター画像か画面から描画して作成する（仮説）。そのため、3 行を CDR で Baseline にした。QR と AR の値は、TOK と同じ決定の方法である | 値は全て知識で決定した。SVG 2 で、ベクター画像に求める要素 |
| CHK | 検査の記録は、検査した成果物と同じレビューに提出する。そのため、TOK が値を有する PDR から AR までの各レビューで、再検査した新しい版の記録を作成する。CAD の表の CHK の行と同じ決定の方法である。記録の欄は、[headers.md](headers.md) にある | 値は全て知識で決定した |
| EVR | 9241-210 の 7.5 は、構想と具体化の評価も含む。そのため、PDR で Initial、CDR で Preliminary にした。$\kappa_{\text{Design}}(7.5) = \text{QR}$ なので、QR で Baseline にした。AR では引き渡す版の評価を追加した版を Updated に、ORR では運用の前の評価を追加した版を Final にした。9241-210 の評価は、ユーザーの要求に照らす評価なので、15288 の工程を妥当性確認にした | 値は全て知識で決定した。15289 の 10.17 の項目と、9241-210 の 7.5 の項目の対応 |
| HDR | 値は PCB と CAD の表と同じである。PCB の表は IPC-2611 の箇条 4.2 を、CAD の表は 16792 の箇条 5.4 を根拠に追加する。この 2 本は分野の規格なので、Design の表では除いた | 7200 の箇条 5 の各項目の要否 |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-24 | 最初の版 |
| 2026-11-25 | 記録の行の成熟度を、規則 WD-17 に合う決定の方法（Baseline と「なし」だけ）に統一した。根拠の水準と、規則の表の水準の関係を記載した |
