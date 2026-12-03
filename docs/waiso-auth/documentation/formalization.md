# プロファイル Docs の定式化

## 範囲

このファイルは、waiso-for-docs が提供するプロファイル $\Pi_{\text{Docs}}$ を規定する。Docs のプロファイルは、メモ書きの水準のドキュメントを成果物にさせない（[requirements.md](../requirements.md)「作るもの」）。Docs の規則の対象は、Docs の成果物と、15289 の型を type に有するほかの分野のドキュメントである（決定 53）。調査と決定のどちらにもない主張には、文の後に「（仮説）」を付ける。

$\Pi_{\text{Docs}}$ の分野の要素 $d$ は Docs である。ほかの 6 個の要素の値と、規則の候補は、次の場所で規定する。

| 要素 | 場所 |
|---|---|
| $\mathrm{Fmt}_{\text{Docs}}$、$Y_{\text{Docs}}$ | このファイルの「成果物の形式」 |
| $K'_{\text{Docs}}$、$\Theta^{0}_{\text{Docs}}$ | [checks.md](checks.md) |
| 規則の候補 | [rule-candidates.md](rule-candidates.md) |
| $\Phi_{\text{Docs}}$、$\Delta_{\text{Docs}}$ | このファイルの「工程と成果物」と、[process.md](process.md) |

Docs を追加すると、決定 53、54 によって、依存の木と型の式が変わる。変わった式は、[formalization/tree.md](../formalization/tree.md) に記載した。既にある成果物の type に 15289 の型を追加する範囲は、このファイルの「既にある成果物の type」に記載する。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization/README.md](../formalization/README.md)、[profiles/generalization-docs-management-math.md](../profiles/generalization-docs-management-math.md) | 記号の表。$Y^{15289}$、$g$、$O$、$W_{\mathrm{LC}}$ |
| [formalization/tree.md](../formalization/tree.md) | $\Pi_d$、$E_\Pi$、$\mathrm{anc}$、$Q(\delta)$、成果物の型の決定の方法 |
| [formalization/review.md](../formalization/review.md) | 判定の値、成果物が記載するしきい値、$\mathrm{fin}$、$\mathrm{hum}$、$\mathrm{pass}_d$ |
| [decisions.md](../decisions.md)、[decisions/design-software-neuralware.md](../decisions/design-software-neuralware.md) | 決定 1〜47。このファイルは、決定 1、37、39、41 を引く |
| [decisions/docs-management-math.md](../decisions/docs-management-math.md) | 決定 49〜60 |
| [profiles/judgment-docs-management-math.md](../profiles/judgment-docs-management-math.md) | メモ書きと成果物を区別する条件、Language Confusion の判定 |
| [survey/docs-standards.md](../survey/docs-standards.md) | Docs の規格、ツール、Language Confusion の調査 |
| [document-items.md](../../waiso/rules/document-items.md) | 分野 0 の規則 WD-1〜WD-18 |
| [design/process.md](../design/process.md) | 成果物の表の形と、根拠の水準 |

## 略語

| 略語 | 元の用語 |
|---|---|
| STE | ASD-STE100 Simplified Technical English |
| Directives | ISO/IEC 専門業務用指針 第 2 部（ISO/IEC Directives, Part 2） |
| DITA | OASIS の Darwin Information Typing Architecture |
| LCB、LPR | Language Confusion Benchmark、Line-level Pass Rate（[survey/docs-standards.md](../survey/docs-standards.md)「英語の用語と Language Confusion」） |
| TBD、TBR | to be determined、to be resolved（ISO/IEC/IEEE 24765 の 3.4168、3.4169） |
| SYRS、SDP、BOM、FAB | 成果物の表の記号。要求仕様、開発の計画、部品表、製造のデータ（[pcb/process.md](../pcb/process.md)） |
| URQ | 成果物の表の記号。ユーザーの要求（[design/process.md](../design/process.md)） |
| IRD、SRS、ICD、SVS | 成果物の表の記号。インターフェース要求ドキュメント、ソフトウェア要求仕様、ソフトウェアのインターフェース管理ドキュメント、妥当性確認の仕様（[software/process.md](../software/process.md)） |
| SARIF | 静的解析の結果の交換の形式（Static Analysis Results Interchange Format） |
| ONNX、NNEF、NIR | モデルのファイルの形式。Open Neural Network Exchange、Neural Network Exchange Format、Neuromorphic Intermediate Representation |
| MSPDI、XER、PMXML | 日程のファイルの形式。Microsoft Project Data Interchange（Microsoft Project の XML の形式）と、Primavera P6 の 2 形式 |
| ほかの 3 字と 4 字の大文字の記号（SCH、LAND、MDL、TSTR など） | 各分野の成果物の表の記号。元の名前は、各分野の process.md の表の「成果物」の列にある。MG と Math の表は、formalization.md にある |
| qmd、YAML | Quarto の Markdown のファイル、qmd のヘッダーに使用するデータの形式（YAML Ain't Markup Language） |
| GUI | グラフィカルユーザーインターフェース（Graphical User Interface） |
| PCB、CAD | プリント基板（Printed Circuit Board）、コンピューターによる設計（Computer-Aided Design）の分野 |
| SW、NW、MG | Software、Neuralware、Management の分野 |
| SRR〜ORR | ECSS（欧州宇宙標準化協力機構。European Cooperation for Space Standardization）の 6 回のレビュー（[design/process.md](../design/process.md)「レビュー」） |

## 規格

$\mathcal{S}'_{\text{Docs}}$ は、次の 21 本である（決定 49、52）。$B_{\text{Docs}} = \emptyset$ で、全ての規格で $\pi(s) = \text{可}$ である（決定 1、37）。水準の意味は、[design/process.md](../design/process.md)「根拠の水準」と同じで、規則の内容を確認した資料を表す。

| 群 | 規格 | 版 | 水準 | 参照した範囲 |
|---|---|---|---|---|
| 本文が無料 | Directives | 第 9 版 2021 | 本文 | 6.4 の表 2、22.2、22.3 |
| 本文が無料 | DocBook | 5.2 | 本文 | article の要素の内容モデル |
| 本文が無料 | Diátaxis | Web サイト | 本文 | The four kinds of documentation |
| 本文が無料 | DITA | 1.3 | 知識 | 要素の内容モデルは附属書にあり、参照していない |
| 本文が無料 | S1000D | Issue 6 | 知識 | 配布のページだけを参照した |
| 手続で取った本文 | ASD-STE100 | Issue 9 | 本文 | 規則 1.1〜9.4 |
| 構成と内容 | ISO/IEC/IEEE 26511、26512、26513 | 2018、2026、2017 | 知識 | 書誌と要旨 |
| 構成と内容 | IEC/IEEE 82079-1 | 2.0 版 2019 | 知識 | 書誌 |
| 文の書き方 | ISO 24495-1 | 2023 | 知識 | 書誌 |
| 文の書き方 | JIS Z 8301 | 2019 | 無料 | 試し読み（目次、1、2） |
| 構成と参照 | ISO 2145、214、7144、690、999 | 1978、1976、1986、2021、1996 | 知識 | 書誌 |
| 用語 | ISO 704、1087、10241-1、30042 | 2022、2019、2011、2019 | 知識 | 書誌 |

Docs の規則は、ほかに次の 3 本を引く。3 本とも、既に $\mathcal{S}$ にある。

- ISO/IEC/IEEE 24765:2017。決定 52 で本文を取った。水準は本文である。15289 の一般の型の定義は、24765 が ISO/IEC/IEEE 15289:2015 から引いた定義で参照する。
- ISO/IEC/IEEE 15289:2019。目次と、箇条 1〜3 の試し読みを参照した。水準は無料である。7.2〜7.8 の一般の内容は試し読みの外にあるので、その内容から立てる規則は知識である。
- ISO 7200:2004。目次を参照した。水準は無料である。

JIS Z 8301 の箇条 1 は、この規格を、規格に準じるドキュメントにも適用できるとする。Directives の起草の規則を WAISO のドキュメントに適用する根拠は、この箇条である（仮説）。JIS Z 8301:2019 は、Directives の第 8 版（2018）を考慮して作成した（箇条 1 の注記 2）。

ISO 30042 の規則の候補は、0 個である。30042 は用語集の交換の形式で、決定 60 は用語の集合 $G$ を作成しない。

## 成果物の形式

### 形式と型

$\mathrm{Fmt}_{\text{Docs}} = \{\text{qmd},\ \text{markdown}\}$ で、拡張子は .qmd と .md である。Docs の型は、決定 53 で選択した形 C による（[profiles/generalization-docs-management-math.md](../profiles/generalization-docs-management-math.md)「型の分離」）。決定 53 は、ドキュメントの type に 15289 の型を記載するとし、型を除かない。そのため、$Y_{\text{Docs}}$ は、15289 の 7 個の一般の型と、記録の型から成る。

```math
Y_{\text{Docs}} = Y^{15289} = \{\text{記述},\ \text{計画},\ \text{方針},\ \text{手順},\ \text{報告},\ \text{要求},\ \text{仕様},\ \text{記録}\}
```

$Y_0 = \{\text{ドキュメント},\ \text{要求仕様}\}$ の型の名前は、$Y_{\text{Docs}}$ の型の名前と違う。そのため、$Y_{\text{Docs}} \cap Y_0 = \emptyset$ で、[formalization/tree.md](../formalization/tree.md) の型が互いに素である条件は成り立つ。

型は、[formalization/tree.md](../formalization/tree.md)「成果物の型と、適用する規則」の方法で、YAML のヘッダーの type の値から決定する。

```math
\mathrm{type}(\delta) = \mathrm{split}(\mathit{type}(\delta)), \qquad
\bigl\lvert \mathrm{type}(\delta) \cap Y_{\text{Docs}} \bigr\rvert \le 1
```

1 個のドキュメントは、15289 の型を 1 個まで有する（仮説）。15289 の型を有しないドキュメントには、全ての型の項目 $R_0$ だけを求める（「成果物の条件」）。15289 の 3.1.14 は、情報項目の型を、あらかじめ決定した一般の基準に合う情報項目の群とする。例えば、計画の型は全ての計画の群である。

要求仕様の qmd は、type に、$Y_0$ の要求仕様と、15289 の型の仕様を記載する。例えば、要求仕様（SYRS）の type の値は「要求仕様、仕様」である。この qmd には、分野 0 の規則（WD と、要求の規則）と、Docs の規則の両方が適用される。要求の文の内容は、分野 0 の要求の規則が判定する（[document-requirements.md](../../waiso/rules/document-requirements.md)）。Docs の規則は、ドキュメントとしての構成と文を判定する。

### 必須の項目 R(y)

型 $y$ の必須の項目の集合 $R(y)$ は、全ての型の項目 $R_0$ と、型ごとの項目 $R_y$ の和である。項目 $r$ は、次のどれかである。

- YAML の欄
- 節の見出し
- 番号付きの列


```math
R(y) = R_0 \cup R_y, \qquad r = (\mathit{key},\ \mathit{where},\ N_r,\ \mathit{cond}_r), \qquad \mathit{where} \in \{\text{yaml},\ \text{heading},\ \text{list}\}
```

$N_r$ は、項目に該当する見出しの名前の集合である。$\mathit{cond}_r(\delta)$ は、項目を求める条件で、記載していなければ常に真である。$N_r$ の値は規則の $\theta_q$ に記載し、人間が承認する。

| 型 | 項目 | where | $N_r$ の既定の値、条件 | 規則 | 水準 |
|---|---|---|---|---|---|
| 全て | 題名 | yaml | title | WD-6。DocBook 5.2 の article は題名を必ず有する | 本文 |
| 全て | 識別のデータフィールド | yaml | legal_owner、identification_number、revision_index、date_of_issue、language_code | WD-5 | 無料 |
| 全て | 管理のデータフィールド | yaml | responsible_department、creator、document_type、document_status | WD-7 | 無料 |
| 全て | 範囲 | heading | 範囲 | WI-1 | 本文 |
| 全て | 参照 | heading | 参照するドキュメント | WI-1 | 本文 |
| 全て | 記号と略語 | heading | 記号と略語、略語、記号、用語と定義。$\delta$ が略語か記号を使用するとき | WI-2 | 本文 |
| 全て | 変更の履歴 | heading | 変更の履歴 | WD-13 | 知識 |
| 計画 | 目的、活動、日程、方法、責任 | heading | 目的、活動、日程、方法、責任 | WI-6 | 本文 |
| 計画 | 資源、リスク | heading | 資源、リスク | WD-14 | 知識 |
| 手順 | 手順の段 | list | 番号付きの列が 1 個以上ある | WI-7 | 本文 |
| 報告 | 対象の活動、結果 | heading | 対象、結果 | WI-8 | 本文 |
| 報告 | 結論 | heading | 結論 | WD-15 | 知識 |
| 方針 | 方針の文、適用する決定 | heading | 方針、適用する決定 | WI-9 | 本文 |
| 記録 | 日付、対象、ツールと版、結果 | yaml | WD-16 の欄 | WD-16 | 知識 |

見出しの項目の $N_r$ には、表の既定の値に加えて、ECSS-E-ST-40C Rev.1 の DRD（附属書 I、M、O、P）の見出しが含まれる。成果物は、ISO/IEC/IEEE 15289 の見出しの代わりに元の規格の見出しを使用できる（ユーザーの指示、2026-12-02）。見出しの一覧は、src/WAISO-harness/waiso_for_docs/items.py の STANDARD_HEADINGS である。例えば、範囲の項目は Introduction で、参照の項目は Applicable and reference documents で満たされる。

要求と仕様の型には、型ごとの項目がなく、$R_{\text{要求}} = R_{\text{仕様}} = \emptyset$ である。仕様の項目は、分野 0 の規則と、各分野の規則が規定する。

項目の根拠は、[rule-candidates.md](rule-candidates.md)「必須の項目の根拠」にある。Directives の表 2 との違いも、同じ節にある。15289 の 7.2〜7.8 は、型ごとの一般の内容を規定する。内容は試し読みの外にあるので、規則 WI-40 は知識の水準である。

## 成果物の条件

メモ書きは、成果物の条件 $\mathrm{deliv}(\delta)$ が偽のドキュメントである。$\mathrm{deliv}(\delta)$ は、[formalization/review.md](../formalization/review.md)「レビューを通る条件」の $\mathrm{pass}_d(k)$ から作成する。$\delta$ に関わる項を取り出し、$k$ を $k^{*}_d$ にする。$k^{*}_d$ は、今の工程を完了するレビューである（[profiles/judgment-docs-management-math.md](../profiles/judgment-docs-management-math.md)「メモ書きと成果物を区別する条件」）。

```math
\mathrm{deliv}(\delta) \iff \mathrm{row}(\delta) \ne \bot \ \land\ \sigma(\delta) = \text{承認} \ \land\ \hat\mu(\delta) \succeq \mu^{*}(\delta, k^{*}_d) \ \land\ \mathrm{miss}(\delta) = \emptyset \ \land\ \mathrm{unresolved}(\delta) = \emptyset \ \land\ \mathrm{submit}(\delta) \ \land\ \mathrm{hum}(\delta)
```

- $\mathrm{row}(\delta)$ は、organize の成果物の表で、パスが $\delta$ に一致する行である。行のないドキュメントは、成果物の表にない作業のファイルで、$\mathrm{deliv}$ は偽になる。
- $\sigma(\delta) = \text{承認}$ は、人間が管理 GUI で $\delta$ を承認したことを表す。S1000D は、データモジュールごとに品質保証の状態（未検証、第 1 の検証、第 2 の検証）を有する。この状態は、承認に該当する（知識）。
- $\mathrm{miss}(\delta)$ と $\mathrm{unresolved}(\delta)$ は、次の式である。

```math
\mathrm{miss}(\delta) = \bigl\{\, r \in R(y(\delta)) : \mathit{cond}_r(\delta) \land \lnot\,\mathrm{has}_r(\delta) \,\bigr\}, \qquad
\mathrm{unresolved}(\delta) = \bigl\{\, (w, \ell) : w \in \{\texttt{TBD},\ \texttt{TBR}\} \text{ が } \delta \text{ の地の文の位置 } \ell \text{ にある} \,\bigr\}
```

$y(\delta)$ は $\mathrm{type}(\delta) \cap Y_{\text{Docs}}$ の要素である。この集合が空なら、$R(y(\delta)) = R_0$ とする。$\mathrm{has}_r(\delta)$ は、項目 $r$ に値か内容があることである。見出しだけで内容のない節は、メモ書きの典型なので、項目がないとみなす。

```math
\mathrm{has}_r(\delta) \iff \begin{cases}
\delta \text{ の YAML の欄 } \mathit{key} \text{ が空でない値を持つ} & \mathit{where} = \text{yaml} \\
\exists h \in H(\delta) :\ \mathrm{name}(h) \in N_r \land \mathrm{body}(h) \ne \emptyset & \mathit{where} = \text{heading} \\
\delta \text{ が番号付きの列を持つ} & \mathit{where} = \text{list}
\end{cases}
```

$\mathrm{body}(h)$ は、子の見出しの下も含め、見出し $h$ の下にある次のブロックの集合である。

- 段落
- 列
- 表
- 数式
- コードのブロック

$\mathrm{name}(h)$ は、見出しの文字列から先頭の番号を除いた文字列である。

$\mathrm{miss}$ と $\mathrm{unresolved}$ の規則を人間が承認した後は、$\mathrm{submit}(\delta)$ が $\mathrm{miss}(\delta) = \emptyset$ と $\mathrm{unresolved}(\delta) = \emptyset$ を含む。規則を承認する前の工程でもメモ書きを判定できるように、$\mathrm{deliv}(\delta)$ にこの 2 個の条件を記載する。

## 検査

$K'_{\text{Docs}}$ は、10 個の検査から成る。検査の名前、入力、kind、式、しきい値は、[checks.md](checks.md)「検査の一覧」にある。$\mathrm{miss}$ を判定する検査は docs-items、$\mathrm{unresolved}$ を判定する検査は docs-placeholder である。

規則の候補は 47 個で、水準ごとの数は本文 35、無料 2、知識 10 である（[rule-candidates.md](rule-candidates.md)）。

## 判定者

$\eta^{\circ}(q) = P$ の規則は 19 個で、docs-language を除く 9 個の検査の行で判定する。$\eta^{\circ}(q) = L$ の規則は 26 個で、エディターが判定する。WI-36 では、プログラムが候補の行を拾い、エディターが候補を判定する。$\eta^{\circ}(q) = \mathrm{LH}$ の規則は、WI-28 と WI-39 の 2 個である。$Q_{\mathrm{aes}} \cap Q_{\text{Docs}} = \{\text{WI-28},\ \text{WI-39}\}$ の判定者は、[formalization/review.md](../formalization/review.md)「成熟度で変わる判定者」の $\eta(q, \delta)$ の式で決定される。最終成果物では、人間が判定する（決定 41）。

Docs の規則は、$d(q) = \text{Docs}$ である。決定 53 の $E_\Pi$ で、$\text{Docs} \in \mathrm{anc}(d)$ が全ての $d \in \{\text{PCB},\ \text{CAD},\ \text{Design},\ \text{SW},\ \text{NW},\ \text{MG},\ \text{Math}\}$ で成り立つ。そのため、tree.md の $Q(\delta)$ の式によって、Docs の規則は、ほかの分野の成果物のうち、type に $Y_{\text{Docs}}$ の型を有するものに適用される。

## 工程と成果物

$\Phi_{\text{Docs}} = \Phi_6 = (\text{SRR},\ \text{PDR},\ \text{CDR},\ \text{QR},\ \text{AR},\ \text{ORR})$ である（決定 39）。Docs では、$\nu(\delta, k) = 0$ である。成果物の表 $\Delta_{\text{Docs}}$ は 17 行で、[process.md](process.md) にある。

- 11 行は、PCB、CAD、Design の表と共通の成果物である。
- 6 行は、Docs だけの成果物である。
  - 情報管理の計画
  - 書き方の方針
  - 情報管理の手順
  - レビューの議事録
  - 検査の結果の記録
  - ドキュメントの評価の報告

表の値が $\mu^{*}(\delta, k)$ である。「成果物の条件」の $\mathrm{deliv}(\delta)$ は、この値と $k^{*}_{\text{Docs}}$ で決定される。

## 既にある成果物の type

決定 53 で、既にある成果物の type に、15289 の型を追加する。$g(\mathrm{row}(\delta))$ は、行 $\mathrm{row}(\delta)$ で「15289 の型」の列に記載した値である。$Y_{\text{Docs}} = Y^{15289}$ なので、型を追加する条件は、ファイルの形式だけで決定される。

```math
\mathrm{ext}(\delta) \in \{\texttt{.qmd},\ \texttt{.md}\} \ \land\ g(\mathrm{row}(\delta)) \in Y_{\text{Docs}} \ \Rightarrow\ \mathrm{type}(\delta) := \mathrm{type}(\delta) \cup \{g(\mathrm{row}(\delta))\}
```

型を追加するのは、成果物の表の行のうち、qmd か markdown のファイルを有する行である。次の表の「追加しない行」は、各分野の formalization.md と process.md が、qmd と markdown でない形式を規定する行である。FAB のように qmd と markdown のファイルを有しない行には、Docs の規則は適用されない。

| 分野 | 表の行の数 | 型を追加する行の数 | 追加しない行 |
|---|---|---|---|
| PCB | 18 | 15 | SCH（SKiDL の Python と KiCad の回路図）、PCB（基板の設計データ）、FAB（ガーバーなど） |
| CAD | 18 | 14 | MDL（STEP）、DRW（PDF、DXF、AP242）、MESH（inp、frd、VTK）、FAB（STEP） |
| Design | 21 | 15 | TOK（JSON）、STY（CSS）、SCR（HTML）、VEC（SVG）、IMG（PNG）、SND（WAV） |
| SW | 25 | 23 | SRC（ソースコード）、SAN（SARIF） |
| NW | 36 | 32 | SRC、SAN、MODL（ONNX、NNEF、NIR）、EVLG（JSON） |
| MG | 13 | 12 | SCH（日程。MSPDI、XER、PMXML） |
| Math | 21 | 15 | SRC、SAN、ZSP（.zed）、GRM（.ebnf）、MML（.mml）、NUM（JSON） |

SW と NW の TSTR と COV は、qmd のファイルと、qmd でないファイル（JUnit XML、LCOV）を有する。型を追加するのは、qmd のファイルだけである。PCB の BOM、LAND、ERC、ASM と、CAD と Design の CHK は、process.md がファイルの形式を規定しない。これらの行では、ファイルが qmd か markdown のときに型を追加する。表の「型を追加する行の数」は、これらの行も含む。

要求と仕様の行のうち、次の 16 行には、Docs の規則が新しく適用される。PCB と CAD の BOM は、ファイルが qmd か markdown のときに適用される。

| 分野 | 行 |
|---|---|
| PCB、CAD | SYRS、BOM |
| Design | URQ、SYRS |
| SW、NW | SYRS、IRD、SRS、ICD、SVS |

例えば、PCB の SDP（開発の計画）では、ライターは qmd の type に「計画」を追加する。この qmd には、WI-6 が求める 5 個の節が必要になる。要求仕様（SYRS）の qmd の type には「仕様」を追加し、type の値は「要求仕様、仕様」になる。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
| 2026-11-28 | 決定 53 に合わせ、$Y_{\text{Docs}}$ に 15289 の全ての型を追加し、要求仕様の qmd にも Docs の規則を適用した。tree.md への変更を tree.md に追加し、「ほかのファイルへの変更」の節を「既にある成果物の type」の節にした。型を追加する行の数を、ファイルの形式で計数した値に修正した。規則の ID を WI の群にした |
| 2026-11-28 | 検査の名前を、checks.md の名前に合わせて、接頭辞 docs- を付けた名前にした。表記のルールに従い、「からなる」を「から成る」にした |
