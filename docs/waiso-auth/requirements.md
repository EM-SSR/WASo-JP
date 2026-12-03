# WAISO-Auth の要件

WAISO-Auth（以下、Auth）は、認証官に提出する前の審査を大規模言語モデル（LLM）にさせるハーネスである。Auth は、WASo-JP の下に作成する。Auth を使用する人は、審査で見付かった違反を、提出の前に修正する。Auth は、どの分野にも使用できる。

## 範囲

このファイルは、ユーザーの 3 個の依頼から抽出した要件をまとめる。対象は、waiso、waiso-auth と、8 個のプロファイルである。設計の選択は、ユーザーの決定による。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [.work/waiso-auth/request.md](../../.work/waiso-auth/request.md) | 最初の依頼 |
| [.work/waiso-auth/request-profiles.md](../../.work/waiso-auth/request-profiles.md) | 2 個目の依頼。Design、Software、Neuralware の 3 個のプロファイルを追加する |
| [.work/waiso-auth/request-docs-mgmt-math.md](../../.work/waiso-auth/request-docs-mgmt-math.md) | 3 個目の依頼。Docs、Management、Math の 3 個のプロファイルを追加する |
| [decisions.md](decisions.md) | ユーザーの決定。このファイルでは「決定 N」と記載する |
| [generalization.md](generalization.md) | 一般化の記号（「記号と略語」の表） |
| [questions.md](questions.md) | ユーザーへの質問 1〜15 |
| [profiles/questions.md](profiles/questions.md) | 3 個のプロファイルについての、ユーザーへの質問 16〜30 |
| [survey/method.md](survey/method.md) | 先行研究を調査するサブエージェントへの指示 |
| [survey/topics.md](survey/topics.md) | 先行研究の調査のトピック |
| [formalization/tree.md](formalization/tree.md) | プロファイルの組 $\Pi_d$ と、依存の木 |
| [ASD-STE100](https://www.asd-ste100.org/) | 簡易技術英語の規格。「構造、コメント、文体」の節の文体の基準 |
| [docs/waiso/](../waiso/README.md) | WAISO のドキュメント。次のファイルを引く。<br>・decisions.md：WAISO の決定。「WAISO の決定 N」と記載する<br>・requirements.md：設計書の要素と規格の対応<br>・generalization.md：一般化の記号<br>・rules/：WAISO の規則 |
| [design/README.md](design/README.md) | waiso-for-design の設計。美しさの規則の判定者 |
| [src/WAISO-harness/data/standards.tsv](../../src/WAISO-harness/data/standards.tsv) | waiso の規格の一覧。「規格」の節が引く規格の版と入手の範囲 |
| [docs/organize/rules.md](../organize/rules.md) | WASo-organize-harness の規則 |
| [docs/society/decisions.md](../society/decisions.md)、[docs/society/formalization.md](../society/formalization.md) | WASo-JP harness の決定と定式化 |

## 略語

このファイルで使用する略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| LLM | Large Language Model（大規模言語モデル）|
| GUI | Graphical User Interface（グラフィカルユーザーインターフェース）|
| PCB | Printed Circuit Board（プリント基板） |
| ERC | Electrical Rules Check（電気的な規則の検査） |
| DRC | Design Rules Check（設計規則の検査） |
| CAD | Computer-Aided Design（コンピューターによる設計）|
| CAE | Computer-Aided Engineering（コンピューターによる解析） |
| STEP | Standard for the Exchange of Product model data。ISO 10303 の、製品データの交換の規格 |
| HAI | Humanity-AI。ユーザーの別のプロジェクトである（決定 47） |
| AI | Artificial Intelligence（人工知能） |
| ISO | International Organization for Standardization（国際標準化機構） |
| IEEE | Institute of Electrical and Electronics Engineers（米国電気電子学会） |
| ID | Identifier（識別子） |
| IEC | International Electrotechnical Commission（国際電気標準会議） |
| IPC | 電子回路の業界団体。元は Institute for Printed Circuits の略で、今はこの略称を団体の名前にしている |
| JIS | Japanese Industrial Standards（日本産業規格）|
| GPS | Geometrical Product Specifications（製品の幾何特性仕様） |
| qmd | Quarto の markdown のファイルの形式 |
| NASA | National Aeronautics and Space Administration（米国航空宇宙局） |
| FDA | Food and Drug Administration（米国食品医薬品局） |
| ASME | American Society of Mechanical Engineers（米国機械学会） |
| V&V | Verification and Validation（検証と妥当性確認） |
| NAFEMS | 有限要素法とシミュレーションの国際団体。元は National Agency for Finite Element Methods and Standards の略で、今はこの略称を団体の名前にしている |
| ESQMS | Engineering Simulation Quality Management Standard。NAFEMS が規定した、シミュレーションの品質を管理する規格 |
| CAx-IF | CAx Implementor Forum。STEP の実装を相互に試験する団体 |
| SEMP | Systems Engineering Management Plan（システムズエンジニアリング管理計画） |
| PMP | Project Management Plan（プロジェクトマネジメント計画書） |
| ConOps | Concept of Operations（運用構想書） |
| SAMP | Strategic Asset Management Plan（戦略的アセットマネジメント計画） |
| ASD-STE100 | ASD Simplified Technical English（簡易技術英語）。ASD は AeroSpace, Security and Defence Industries Association of Europe（欧州航空宇宙防衛工業会）である |

## 用語

このファイルで、次の用語は次の意味で使用する。

| 用語 | 意味 |
|---|---|
| 認証官 | 成果物を規格に照らして審査し、認証を出力する人 |
| 検閲 | エージェントの通信、管理システムへの記載、チャットへの文の 3 種類を、出力する前にエディターがルールで判定し、違反があれば差し戻すこと |
| ブートストラップ | Auth を作成する手順。「作業の順序」の節の 3 で、フェーズの順に進める |
| ハーネス | LLM のエージェントに作業をさせるための、次のものの組。<br>・管理システム<br>・フック<br>・スキル<br>・検査 |
| プロファイル | 分野ごとの、次のものの組。式は [formalization/tree.md](formalization/tree.md) の $\Pi_d$ である。<br>・成果物の形式と型<br>・検査<br>・工程の列<br>・成果物<br>・しきい値 |
| Language Confusion | LLM の出力に、指定した言語と別の言語が混ざる現象 |

## 作成するもの

作成するものは次の 10 個である。表の最初の 4 個は決定 13 による。次の 3 個は、2 個目の依頼が求めるプロファイルである。最後の 3 個は、3 個目の依頼が求めるプロファイルである。どちらの依頼でも、3 個のプロファイルは、Auth で並列に作成する。

| 名前 | 役割 |
|---|---|
| waiso | 規格のデータ。既にある WAISO（[docs/waiso](../waiso/README.md)）である。CAD の規格もここに追加する。次のデータを有する。<br>・規格の一覧<br>・和訳<br>・用語集<br>・規則の表<br>・規格同士の対応 |
| waiso-auth | 分野によらない審査の仕組み。waiso-auth はプラグインで、認証官に提出する前の審査を LLM にさせる。日本語の校正には WASo-JP を使用する。次のものを有する。<br>・所見、分類、判定の値、判定者の分類の方法、承認、工程の式<br>・表題欄の検査、ドキュメントの種類の検査、要求の文の検査 |
| waiso-for-pcb | プリント基板（PCB）の分野の検査と工程の表。今の WAISO が有する次のものを有する。<br>・KiCad の ERC<br>・KiCad の DRC<br>・導体の検査<br>・参照指定の検査<br>・PCB の工程の表 |
| waiso-for-cad | 機械設計の分野の検査と工程の表。CAD と CAE で作成した成果物を審査する。新しく作成する。次のものを有する。<br>・STEP のファイルの検査<br>・FreeCAD の検査<br>・メッシュの検査<br>・解析の報告書の検査<br>・CAD の工程の表 |
| waiso-for-design | デザインの分野。このプロファイルは、規格に基づくデザインを提供する。そのデザインは、人間の視覚、聴覚などの感覚と認知に合わせる。依頼は、美意識にも合うデザインを求める。美しさの規則の合否は、[design/](design/README.md) の設計が規定する判定者が決定する。新しく作成する |
| waiso-for-software | ソフトウェアの分野。このプロファイルは、ウォーターフォール開発の基盤になる。依頼の言葉は「ウォーターフォール開発をソフトウェアで実施するための基盤として運用する」である。新しく作成する |
| waiso-for-neuralware | ニューラルウェアの分野。ニューラルウェアは、ソフトウェアの上で動く。このプロファイルは、主に AI の安全管理と性能評価をする。ニューラルウェアは、LLM を含む広義の言語モデルに加えて、次の AI を含む（決定 47）。<br>・言語以外のモデル<br>・従来型以外のニューラルネットワーク<br>依頼は、このプロファイルが HAI に必要であるとする。今回のタスクは、HAI から確認したユースケースの一つである。依頼によれば、次のブートストラップでも、このプロファイルが必要になるかもしれない。新しく作成する |
| waiso-for-docs | 技術ドキュメントの分野。このプロファイルは、ドキュメントを成果物の水準で記載させる。依頼の言葉は「メモ書きレベルの内容を成果物にされては困る」である。新しく作成する |
| waiso-for-management | 計画とアセットマネジメントの分野。このプロファイルは、ミクロの計画とマクロの計画の両方を扱う。依頼は、賢い計画を立てられるようにすることを求める。計画の合格基準は、調査 management-standards の結果から、定式化で決定する。依頼は、プロジェクトの計画と進行に、ミクロの単位でもアセットマネジメントが必要であるとする。依頼の言葉は「とにかく計画が賢くないなら全てダメになる」である。新しく作成する |
| waiso-for-math | 数学を扱う分野。数学を扱う ISO の規格があれば、このプロファイルはそれを使用する。ISO の規格がない範囲では、数学を扱うほかの規格を使用する。依頼の言葉は「数学の美しさは芸術だが、数学そのものを芸術にしてはいけない」である。新しく作成する |

依存は木である。矢印は、依存する側から依存される側に向く。

```mermaid
flowchart BT
  pcb["waiso-for-pcb"] --> auth["waiso-auth"]
  cad["waiso-for-cad"] --> auth
  design["waiso-for-design"] --> auth
  software["waiso-for-software"] --> auth
  neural["waiso-for-neuralware"] --> software
  docs["waiso-for-docs"] --> auth
  management["waiso-for-management"] --> auth
  math["waiso-for-math"] --> auth
  auth --> waiso["waiso"]
```

waiso-for-neuralware は、waiso-for-software に依存する（決定 38）。waiso-for-neuralware は、waiso-for-software を通して waiso-auth を使用する。waiso-for-docs、waiso-for-management、waiso-for-math の 3 個は、今の図では waiso-auth だけに依存する。この 3 個とほかのプロファイルの間の辺は、ユーザーへの質問で決定する。

## スキルの登録

スキルは、D:\work とグローバルの両方に登録する。出典は、最初の依頼（request.md）の冒頭の段落である。依頼はそこで、Auth を D:\work とグローバルに登録することを求める。

## 規格

電子回路では、依頼の表の 20 本に、WAISO の決定 2 で基準にした IPC-7352 を追加した 21 本を使用する。機械では、決定 4、6、17 の規格を追加する。ドキュメントと工程の 5 本は、全ての分野で共有する（決定 15）。JIS は訳語の根拠に使用する。次の 3 団体の規格は、最新版を基準にする。

- IEC
- ISO
- IPC

使用する規格を群に分類すると、次のとおりである。

| 群 | 規格 |
|---|---|
| ドキュメントと工程 | ISO 29845、ISO 7200、ISO/IEC/IEEE 15289、ISO/IEC/IEEE 15288、ISO/IEC/IEEE 29148 |
| 電気技術のドキュメント | IEC 61082-1、IEC 60617、IEC 81346-1、IEC 81346-2 |
| PCB と組立て | IPC-2221、IPC-2152、IPC-7351、IPC-7352、IPC-2611、IPC-2612、IPC-6012、IPC J-STD-001、IPC-A-610 |
| 国内の規格 | JIS C 0617、JIS C 1082、JIS C 0452 |
| 機械の寸法と幾何公差（ISO GPS、決定 4） | ISO 8015、ISO 1101、ISO 5459、ISO 14405-1、ISO 286-1、ISO 286-2、ISO 2768、ISO 22081 |
| 機械の製図と STEP（決定 17） | ISO 128、ISO 129-1、ISO 5457、ISO 10209、ISO 7573、ISO 6433、ISO 16792、ISO 10303-21、ISO 10303-242、ISO 10303-59、CAx-IF の推奨手順 |
| 機械の解析の報告書（決定 6） | NASA-STD-7009B、FDA の 2016 年と 2023 年のガイダンス、ASME V&V 10、V&V 20、V&V 40、NAFEMS ESQMS、日本計算工学会 HQC001 |

2 個目の依頼が挙げた規格の表は、最初の依頼の表と同じである。その表に並ぶ規格は、全て既に waiso の規格の一覧にある。

3 個目の依頼は、Management の規格の例として、次の規格を挙げる。依頼は、ほかの規格もメインエージェントが探して集めることを求める。依頼によれば、原文が発行元のオンラインストアで無料のとき、メインエージェントは、入手の手続をユーザーに頼む。

| 依頼の区分 | 規格 |
|---|---|
| 小計画ごとのドキュメント | ISO/IEC/IEEE 24748-4:2026（SEMP）、16326:2019（PMP）、29148:2018（ConOps）、15289:2019 |
| 長期計画 | ISO 21502:2020、21503:2022、21504:2022、56001:2024、55001:2024（SAMP。箇条 6.2.1、4.5、10.3） |

新しい 6 個の分野では、規格を探す調査をトピックごとに行う（[survey/topics.md](survey/topics.md)）。トピックと規格の決定は、次のとおりである。3 個目の依頼が挙げた分野では、規格をまだ決定していない。

| 分野 | 調査のトピック | 規格の決定 |
|---|---|---|
| デザイン | design-standards | 決定 33 |
| ソフトウェア | software-standards、software-languages | 決定 34 |
| ニューラルウェア | neuralware-standards、neuralware-models | 決定 35 |
| ドキュメント | docs-standards | 質問で決定する |
| マネジメント | management-standards | 質問で決定する |
| 数学 | math-standards | 質問で決定する |

トピック software-languages と neuralware-models は、決定 46 と 47 を受けて追加した。

設計書の各要素に適用する規格は、最初と 2 個目の依頼が表で挙げた。その表は、WAISO の要件（[docs/waiso/requirements.md](../waiso/requirements.md)）の「設計書の要素と規格の対応」の表と同じである。ランドパターンの基準は、WAISO の決定 2 で IPC-7352 にした。IPC-7351 は参考にする。

## 作業の順序

この節の要求の出典は、3 個の依頼にある、次の 3 か所である。

- 番号付きの方針の箇条（和訳、統合、校正の分担）
- qmd（Quarto の markdown）で記述することを求める段落
- 規格化の後に質問を立て、許可の後に定式化とブートストラップに進むことを求める段落

3 個目の依頼は、方針の箇条 2 を変えた。ほかの箇所は、3 個の依頼で同じ内容である。

1. 規格の原文のうち、無料で入手できる範囲を、まず単純に和訳する。和訳にも WASo-JP を使用する。
2. 和訳を完了した後に、和訳した版の規則を、次のフレームワークと統合する。
   - WASo-JP のルール
   - WASo-organize-harness の規則（[docs/organize/rules.md](../organize/rules.md)）
   - WAISO の規則（[docs/waiso/rules](../waiso/rules/README.md)）
3. 規格がそろったら、メインエージェントがユーザーへの質問を立てる。ユーザーが許可したら、メインエージェントが厳密な定式化を記載する。その後、Auth を作成する手順（ブートストラップ）を、フェーズの順に進める。

### 3 個目の依頼で変わった方針

3 個目の依頼の作業では、方針の箇条 2 は次のとおりである。

- ISO 規格が使用する英語の用語は、無理に和訳しなくてよい。依頼の言葉は「ISO 規格ならしょうがない英語を無理に和訳しなくていいです」である。
- 英語を使用するときは、Language Confusion を起こさないようにする。
- 規格の規則は、ほかのフレームワークと統合する。
- 作業には、全て WASo を使用する。

そのため、手順 1 で和訳するときも、ISO 規格が使用する英語の用語は英語のまま使用してよい。

### 和訳と執筆の分担

和訳と執筆の分担は次のとおりである。

- 和訳と執筆はサブエージェントがする。メインエージェントは、ファイルを記載するのを控える。記載するかどうかは、記載する利益の大きさを確認して、メインエージェントが判断する（[docs/society/decisions.md](../society/decisions.md) の決定 6）。
- 原文を指示の種類ごとに切り分け、仕事を分担する。例えば、文法の指示と語彙の指示は、別のサブエージェントに提供する。
- 1 段目のサブエージェントの成果物は、その下のサブエージェントが校正する。基準は、既にある WASo-JP の記述とガイドである。
- 校正者は、基準からのずれを全て違反として挙げる。修正案は出さず、違反の列挙に徹する。
- 2 度目の校正をする校正者は、1 度目の校正者とは別のコンテクストを有する。
- 規格の和訳は qmd で記載する。

## 管理システムと管理 GUI

この節の内容は、[requirements-gui.md](requirements-gui.md) にある。

## 一般化

この節の要件の出典は、最初の依頼の終わりにある段落である。その段落は、要件を LLM に対するコンテクストエンジニアリングの問題として一般化することを求める。

Auth は、分野 $d$ の規格の集合 $\mathcal{S}_d$ を入力にして、審査に使用する次の五つを作成する。

- 用語集 $T_d$
- 規則 $Q_d$
- 工程の列 $\Phi_d$
- 成果物 $\Delta_d$
- 規格同士の対応 $M_d$

記号は WAISO の一般化（[docs/waiso/generalization.md](../waiso/generalization.md)）に統一する。

```math
\mathcal{S}_d \;\mapsto\; (T_d,\ Q_d,\ \Phi_d,\ \Delta_d,\ M_d), \qquad d \in \{\text{PCB},\ \text{CAD},\ \text{Design},\ \text{Software},\ \text{Neuralware},\ \text{Docs},\ \text{Management},\ \text{Math}\}
```

審査は、成果物 $\delta \in \Delta_d$ を規則で判定し、違反の集合 $V(\delta)$ を返す。

```math
V(\delta) = \{\, q \in Q_d : \delta \text{ が } q \text{ に反する} \,\}
```

分野ごとの違いは、入力の規格の集合に置く。手順は、全ての分野で同じにする。メインエージェントは、先行研究を参照し、要件を LLM に対するコンテクストエンジニアリングの問題として一般化する。調査の指示は [survey/method.md](survey/method.md) にある。

## 構造、コメント、文体

この節の要件の出典は、3 個の依頼の後半にある、次の主題の段落である。

- 構造
- コメントアウト
- ASD-STE100（簡易技術英語の規格）

### 構造

- 実装したファイルは、プロジェクトとして構造化する。構造化は、要素を分類して分類することである。
- ディレクトリーは、中に置くものができてから作成する。
- ファイルは、主題ごとのディレクトリーで分類する。1 ファイルには一つの主題を記載する。
- 作成するのは、要件が求めるものに限る。

### コメント

- コメントは、後で保守者が参照するために記載する。
- コメントには、コードから読み取れない事実を記載する。例えば、次の事実である。
  - 値の理由
  - 前提
  - 単位
  - 根拠の規格の箇条
- 作業の報告は、コミットメッセージとログに記載する。
- 保守者が必要とする情報は、コードの書き方そのものにも反映する。

### 文体

- ドキュメントとコメントは、全て日本語で、ASD-STE100 の和訳として記載する。ASD-STE100 は、技術ドキュメントに使用する英語の語彙と文法を制限する。
- 語は、日本の技術者が設計書や会議で使用するものを選択する。日本の技術者がカタカナ語か英字で呼ぶ語は、カタカナ語か英字で記載する。例えば、コンピューターのメモリーは「メモリー」と記載する。
- 対象は、その性質を肯定の形で記載して説明する。例えば、りんごの説明には「赤い」と記載する。
- 数式を中心に記載する。
- 文章は、見出し、表、インデント、区切りで構造化する。
- 読み手は人間である。
- 記載するべきことを記載する。
- 内容の分量に濃淡を付ける。
- 事実と結論は言い切る。ほかの文は、である体の論文にある丁寧な文体で記載する。文末の形に変化を付ける。手本はユーザーの文章である。

## 要求仕様の項目

ISO/IEC/IEEE 29148 の箇条 9.5.2〜9.5.19 が挙げる項目と、このファイルの節は、次のとおりに対応する。

| 29148 の項目 | このファイルの節か、項目を除いた理由 |
|---|---|
| 9.5.2 目的、9.5.3 範囲 | 冒頭の段落と「範囲」 |
| 9.5.4 概要、9.5.5 機能要件 | 「作るもの」と「一般化」 |
| 9.5.6 ユーザビリティー要件、9.5.8 インターフェース要件 | 「管理システムと管理 GUI」 |
| 9.5.7 性能要件 | 除いた。依頼の要件は、全てほかの項目に該当する |
| 9.5.9 システムの運用 | 「作業の順序」 |
| 9.5.10 モードと状態 | 「管理システムと管理 GUI」の状態の図 $g_h(M)$ |
| 9.5.11 物理的な特性、9.5.12 環境条件、9.5.17 包装と輸送 | 除いた。成果物は、ソフトウェアとドキュメントだけである |
| 9.5.13 セキュリティー要件 | 「管理システムと管理 GUI」のフックと強制 |
| 9.5.14 情報管理、9.5.16 ライフサイクルにわたる維持 | 「構造、コメント、文体」 |
| 9.5.15 方針と規制 | 「規格」 |
| 9.5.18 検証 | 「検証」 |
| 9.5.19 前提と依存 | 「作るもの」の依存の木 |

## 検証

各節の要求を検証する方法は、次のとおりである。

| 節 | 検証の方法 |
|---|---|
| 作成するもの、スキルの登録 | 検査。D:\work とグローバルのスキルの一覧に、10 個の名前がある |
| 規格 | 検査。waiso の規格の一覧に、表の規格と、決定で決定した規格がある |
| 作業の順序 | 検査。規格の和訳の qmd と、校正の記録がある |
| 管理システムと管理 GUI | 実演。表の要件ごとに、管理 GUI で操作して確認する |
| 一般化 | 分析。[generalization.md](generalization.md) の式で、全ての分野の審査が同じ手順になることを確認する |
| 構造、コメント、文体 | 試験。tools/check/lint.py の結果と、waso_review の判定で確認する |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-23 | 最初の版。waiso と waiso-auth と、2 個のプロファイルの要件を記載した |
| 2026-11-24 | request-profiles.md の依頼から、3 個のプロファイルの要件と、WD-13 が求める節を追加した |
| 2026-11-24 | 決定 33〜47 に合わせて、HAI と waiso-for-neuralware の記述と、依存の木を修正した |
| 2026-11-28 | request-docs-mgmt-math.md の依頼から、3 個のプロファイルの要件を追加した。WD-33 と WD-34 が求める節を追加した。レビューの指摘に従い、文と表を修正した |
| 2026-11-30 | 構造の規則 F-1 の字数の最大値を超えたので、節「管理システムと管理 GUI」を [requirements-gui.md](requirements-gui.md) に分割した。語彙を分野の標準の用語に修正した |
