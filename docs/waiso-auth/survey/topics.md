# WAISO-Auth の先行研究で調査するトピック

このファイルには、WAISO-Auth の先行研究を調査するトピックを列挙する。本文に記載するパスは、リポジトリー WASo-JP のルートを起点にした相対パスである。

## 範囲

このファイルは、14 個のトピックの対象と調査することを、依頼ごとの節で規定する。survey/ にある mesh-quality.md は、決定 21 のしきい値の調査である。この調査は、14 個のトピックとは別に行った。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [method.md](method.md) | 調査の方法、出典の記録、ドキュメントの形 |
| [abbreviations.md](abbreviations.md) | トピックの節に出てくる略語の元の用語 |
| [docs/waiso/survey/](../../waiso/survey/README.md) | 既にある WAISO の調査 |
| [docs/society/survey/](../../society/survey/) | 既にある WASo-JP harness の調査 |

## 重なる調査

各トピックの「重なる WAISO の調査」は、既にある WAISO の調査（[docs/waiso/survey/](../../waiso/survey/README.md)）のうち、そのトピックと重なるファイルである。WAISO-Auth の調査（このディレクトリー）か、WASo-JP harness の調査（[docs/society/survey/](../../society/survey/)）と重なるときは、そのファイルも挙げる。担当のサブエージェントは、重なる点ではそのファイルを参照し、新しく調査した点を記載する。

## 最初の依頼のトピック

### conformity-assessment

- 対象：適合性評価の規格
  - ISO/IEC 17000 の群のうち、ISO/IEC 17020、17025、17065、17067
  - 供給者の自己適合宣言の ISO/IEC 17050
- 調査すること：認証官が審査で確認する事項と、求める記録
- 重なる WAISO の調査：lifecycle-trace.md（人間の承認と来歴）

### compliance-checking

- 対象：規則の自動適合検査
  - 建築の BIM の自動適合テスト
  - 規制の文から規則を作成する研究
  - LLM（大規模言語モデル）による適合検査
  - NIST の OSCAL
- 調査すること：プログラムで判定する項目と、LLM で判定する項目の分担の方法。それぞれの判定の再現率と適合率
- 重なる WAISO の調査：requirement-extraction.md（プログラムと LLM の判定の分担の方法）、standards-integration.md（規則の定義、実装、評価の分離の方法）

### mechanical-drawing-standards

- 対象：
  - 機械製図の規格：ISO 128 の群、ISO 129-1
  - 寸法公差と幾何公差の規格：ISO GPS の群（ISO 1101、ISO 5459、ISO 14405-1、ISO 286、ISO 2768、ISO 8015）、ASME Y14.5
  - 3D モデルに寸法と公差を表示する規格：ISO 16792、ASME Y14.41
  - 対応する JIS：JIS B 0001、JIS B 0021、JIS B 0401、JIS B 0405 など
- 調査すること：各規格の版、無料の範囲、価格
- 重なる WAISO の調査：standards-integration.md（規格同士の対応の型）、translation-terms.md（用語集）

### cae-standards

- 対象：CAE の V&V と品質管理の規格
  - ASME V&V 10、V&V 20、V&V 40
  - NAFEMS の ESQMS など
- 調査すること：各規格の版、無料の範囲、価格と、審査で求める記録
- 重なる WAISO の調査：lifecycle-trace.md（15288 の検証と妥当性確認の工程）

### cad-model-checking

- 対象：CAD モデルと製品データの品質をテストする方法
  - ISO 10303-59
  - ISO 10303-242 の PMI
  - SASIG PDQ と VDA 4955
  - NIST が MBE で PMI を試験した事例
  - CAx-IF の推奨手順
- 調査すること：プログラムで判定できる項目と、使用できるオープンソースのツール
- 重なる WAISO の調査：circuit-design.md（規則の述語とパラメーター）

## 2 個目の依頼のトピック

次の 3 個のトピックでは、プロファイルの規格を探す。

- design-standards：waiso-for-design の規格
- software-standards：waiso-for-software の規格
- neuralware-standards：waiso-for-neuralware の規格

neuralware-models は決定 47 を、software-languages は決定 46 を受けて追加した。neuralware-models では waiso-for-neuralware の対象を、software-languages では waiso-for-software の対象の言語を広げる。

### design-standards

- 対象：人間の知覚と認知に合わせるデザインの規格と研究
  - 視覚と操作：ISO 9241 の群（-11、-110、-112、-125、-210、-303 など）、WCAG 2.2 と ISO/IEC 40500、JIS X 8341-3
  - 色：CIE 15、ISO/CIE 11664（CIEDE2000 を含む）、IEC 61966-2-1（sRGB）
  - 安全色、安全標識、図記号：ISO 3864、ISO 7010、ISO 22727、ISO/IEC 11581、JIS Z 9103
  - 高齢者と障害者への配慮：ISO/IEC Guide 71、ISO 24500〜24505、JIS S 0031〜0033
  - 聴覚：ISO 226（等ラウドネス曲線）、ITU-R BS.1770 と EBU R 128（ラウドネス）、ISO 7731（危険を知らせる聴覚の信号）、IEC 60601-1-8（医用電気機器の警報）
  - 美しさの評価：レイアウトの美しさを計算する式、色の調和の研究、視覚と言語のモデル（VLM）で美しさを評価する研究
  - デザインの成果物の形式：W3C の Design Tokens Community Group の形式、SVG、CSS、画像のファイル、音声のファイル
- 調査すること：
  - 各規格の版、無料の範囲、価格、対応する JIS
  - プログラムで判定できる量（コントラスト比、色差、ラウドネス、文字の大きさなど）の式と、その量を計算するツール
  - 人間か LLM が判断する量
  - デザインを「提供する」ときの成果物の形
- 重なる WAISO の調査：WAISO の調査とは重ならない。WAISO-Auth の調査では、compliance-checking.md（判定者の分類の方法）が重なる

### software-standards

- 対象：ウォーターフォール開発のソフトウェアの規格と研究
  - 工程：ISO/IEC/IEEE 12207、JIS X 0160、ECSS-E-ST-40C、ECSS-Q-ST-80C
  - 設計の記述：ISO/IEC/IEEE 42010、IEEE 1016
  - 試験：ISO/IEC/IEEE 29119 の群
  - 品質：ISO/IEC 25010、ISO/IEC 25023、JIS X 25010、ISO/IEC 5055
  - レビュー：ISO/IEC 20246、IEEE 1028
  - ユーザーのドキュメント、計画、語彙：ISO/IEC/IEEE 26514、26515、16326、24765
  - 参考にする安全の規格：IEC 61508-3、DO-178C（工程ごとの目的の表の形）
- 調査すること：
  - 各規格の版、無料の範囲、価格、対応する JIS
  - 工程の列と、各レビューの成果物と合否の条件
  - 要求、設計、コード、試験の間のトレース
  - プログラムで判定できる量（試験の結果、網羅率、静的解析、複雑度、トレースの欠け）と、そのツール
  - LLM によるコードレビューと要求の検査の精度の研究
- 重なる WAISO の調査：lifecycle-trace.md、requirement-extraction.md

### neuralware-standards

- 対象：AI の管理、安全、性能評価の規格とフレームワーク
  - 概念と工程：ISO/IEC 22989、ISO/IEC 23053、ISO/IEC 5338
  - 管理とリスク：ISO/IEC 42001、JIS Q 42001、ISO/IEC 23894、ISO/IEC 42005
  - 品質と頑健性：ISO/IEC 25059、ISO/IEC 24029-1、24029-2、ISO/IEC TR 24027、TR 24028、ISO/IEC TS 8200、ISO/IEC TR 5469、ISO/IEC 5259 の群、ISO/PAS 8800、ISO/IEC 12792
  - 国と地域のフレームワーク：
    - NIST AI RMF 1.0、NIST AI 600-1、NIST AI 100-2
    - EU の AI 法（規則 (EU) 2024/1689）と、CEN-CENELEC JTC 21 の整合規格
    - 日本の AI 事業者ガイドライン
    - 日本の AI セーフティ・インスティテュート（AISI）が公表した「AI セーフティに関する評価観点ガイド」と「AI セーフティに関するレッドチーミング手法ガイド」
  - 人とエージェントの相互作用（Human-Agent Interaction）の設計の指針の研究
- 調査すること：
  - 各規格の版、無料の範囲、価格、対応する JIS
  - AI の成果物（モデルカード、データシート、評価の報告書、リスクの記録）の形式と項目
  - プログラムで測定できる量（ベンチマークの正解率、校正の誤差、頑健性、バイアスの指標）と、そのツール（inspect_ai、lm-evaluation-harness、HELM、garak、PyRIT、fairlearn、Adversarial Robustness Toolbox など）
  - LLM で LLM を評価するときの、評価の信頼性の研究
  - ソフトウェアの工程の規格との関係
- 重なる WAISO の調査：lifecycle-trace.md。WAISO-Auth の調査では、conformity-assessment.md、compliance-checking.md の 2 個が重なる

### neuralware-models

- 対象：neuralware-standards が扱わなかった AI の規格と評価の方法
  - 言語以外のモデル：画像、音声、強化学習、時系列などの AI
  - 従来型以外のニューラルネットワーク：スパイキングニューラルネットワーク、ニューロモーフィックなハードウェア、量子化と低精度の演算、物理のニューラルネットワークなど
- 調査すること：
  - 各規格の版、無料の範囲、価格、対応する JIS
  - モデルの形式（ONNX など）
  - プログラムで測定できる量と、そのツール
- 重なる WAISO の調査：WAISO の調査とは重ならない。WAISO-Auth の調査では、neuralware-standards.md が重なる

### software-languages

- 対象：Python、C と C++、Rust、Haskell、Lean の 5 個の言語の検査のツールと、言語を後から足せる検査の形
  - 言語ごとのツール：試験、網羅率、静的解析、型の検査、複雑度、証明の検査
  - 言語によらない形：言語サーバー、SARIF、LCOV などの共通の出力の形式
- 調査すること：
  - 言語ごとのツールと、そのツールが記載する結果の形式
  - 共通の出力の形式が有する項目と、その形式を記載できるツール
  - 網羅率の種類（命令、分岐、MC/DC）ごとに、測定できるツール
- 重なる WAISO の調査：WAISO の調査とは重ならない。WAISO-Auth の調査では、software-standards.md が重なる

## 3 個目の依頼のトピック

3 個目の依頼は、.work/waiso-auth/request-docs-mgmt-math.md である。次の 3 個のトピックでは、プロファイルの規格を探す。

- docs-standards：waiso-for-docs の規格
- management-standards：waiso-for-management の規格
- math-standards：waiso-for-math の規格

operator-gui では、管理 GUI の操作しやすさを合否の条件にするための規格と研究を探す。

### docs-standards

- 対象：技術ドキュメントの規格と研究
  - 情報の構成と内容：ISO/IEC/IEEE 15289、ISO/IEC/IEEE 26511〜26515、IEC/IEEE 82079-1
  - 文の書き方：ISO 24495-1（平易な言葉）、ASD-STE100、ISO/IEC 専門業務用指針 第 2 部（規格の起草の規則）、JIS Z 8301
  - 構成と参照：ISO 2145（箇条の番号）、ISO 690（参考文献）、ISO 214（抄録）、ISO 999（索引）、ISO 7144
  - 用語：ISO 704、ISO 1087、ISO 10241-1、ISO 30042（TBX）
  - 構造化した形式：OASIS の DITA、DocBook、S1000D、Diátaxis
  - LLM の出力で、指定と違う言語が混ざる現象（Language Confusion）の研究
- 調査すること：
  - 各規格の版、無料の範囲、価格、対応する JIS
  - ドキュメントの種類ごとの必要な項目と、項目の欠けをプログラムで判定する方法
  - メモ書きと成果物を区別する条件（成熟度、完全性、検証の記録）
  - プログラムで測定できる量（読みやすさの指標、用語の一貫性、リンクと相互参照、見出しの構造）と、そのツール（Vale、textlint など）
  - LLM によるドキュメントのレビューの精度
  - 英語の用語を和文に混ぜるときの扱いと、Language Confusion を減らす方法
- 重なる WAISO の調査：requirement-extraction.md、translation-terms.md。WAISO-Auth の調査では、compliance-checking.md が重なる。WASo-JP harness の調査では、lexical-check.md と discourse-structure.md が重なる

### management-standards

- 対象：計画、プロジェクト、アセットマネジメントの規格と研究
  - 技術と管理の計画：ISO/IEC/IEEE 24748-1、24748-4:2026（SEMP）、16326:2019（PMP）、29148:2018（ConOps）、15289:2019、15288:2023
  - プロジェクト、プログラム、ポートフォリオ：ISO 21500:2021、21502:2020、21503:2022、21504:2022、21505、21506、21508（アーンドバリュー）、21511（WBS）、ISO 10006
  - リスクとイノベーション：ISO 31000、IEC 31010、ISO 56001:2024、ISO 56002
  - アセットマネジメント：ISO 55000、55001:2024（箇条 6.2.1、4.5、10.3）、55002、ISO/IEC 19770-1
  - 宇宙と政府の計画の規格と指針：
    - ECSS-M-ST-10C、ECSS-M-ST-60C、ECSS-M-ST-80C
    - NASA の NPR 7120.5、NPR 7123.1、NASA Systems Engineering Handbook
    - GAO の Schedule Assessment Guide と Cost Estimating and Assessment Guide
    - DCMA の 14 項目の日程の評価
  - LLM の計画の能力と、計画を外部の検証器で検査する研究（PlanBench、LLM-Modulo など）
- 調査すること：
  - 各規格の版、無料の範囲、価格、対応する JIS
  - 計画のドキュメントの必要な項目と、ゲートの合否の条件
  - プログラムで判定できる計画の量（論理のつながりの欠け、余裕日数、クリティカルパス、資源の過負荷、CPI と SPI など）の式と、そのツールと、日程のファイルの形式
  - ミクロの計画（エージェントの作業のタスク）とマクロの計画（プログラム、ポートフォリオ、長期の保全）を同じ式で扱う方法
  - LLM が立てた計画の誤りの種類と、検証器と組み合わせたときの正解率
- 重なる WAISO の調査：lifecycle-trace.md。WAISO-Auth の調査では、software-standards.md と conformity-assessment.md が重なる

### math-standards

- 対象：数式の表記、数値の計算、証明の規格と研究
  - 量と記号：ISO 80000-1、ISO 80000-2:2019、IEC 80000-13、JIS Z 8000 の群
  - 数値の計算：ISO/IEC 60559（IEEE 754）、ISO/IEC 10967 の群
  - 統計と測定の不確かさ：ISO 3534-1、ISO 3534-2、ISO 5725 の群、JCGM 100（GUM）、JCGM 200（VIM）、ISO 16269 の群
  - 数式の形式：W3C の MathML、OpenMath
  - 形式仕様と証明：ISO/IEC 13568（Z 記法）、ISO/IEC 13817-1（VDM）、ISO/IEC 14977（EBNF）、Lean と mathlib、Isabelle、Rocq（Coq）の証明の検査
  - 数式と証明の書き方の指針：NIST DLMF の記法、AMS の書式の指針、Knuth らの Mathematical Writing、Halmos の How to Write Mathematics
  - LLM が証明と計算で出力する誤り、証明の検査、自動の形式化の研究
- 調査すること：
  - 各規格の版、無料の範囲、価格、対応する JIS
  - プログラムで判定できる量（未定義の記号、記号と単位の表記、数値の再現、証明の検査の結果）と、そのツール
  - 数式の美しさの評価と、数式の正しさの評価を分離する方法。依頼の言葉は「数学の美しさは芸術だが、数学そのものを芸術にしてはいけない」である
  - LLM の証明と計算の誤りの種類と、検証器と組み合わせたときの正解率
- 重なる WAISO の調査：WAISO の調査とは重ならない。WAISO-Auth の調査では、software-languages.md と compliance-checking.md が重なる

### operator-gui

- 対象：人間がエージェントの作業を監督し、操作する画面の規格と研究
  - 対話と表示の原則：ISO 9241-11、-110、-112、-210
  - 制御室と監視の画面：ISO 11064 の群、NUREG-0700、ANSI/ISA-101.01
  - 状況認識の測定の方法（Endsley の SAGAT）と、作業負荷と使いやすさの尺度（NASA-TLX、SUS）
  - LLM のエージェントの作業を人間が監督する画面の研究（Magentic-UI、AutoGen Studio、LangGraph Studio など）
- 調査すること：
  - 各規格の版、無料の範囲、価格、対応する JIS
  - 操作しやすさを合否の条件にする量（課題の完了時間、誤りの数、状況認識の得点、尺度の得点）と、その測定の方法
  - 人間が計画、コンテクスト、承認を変えるときの画面の要素と、その評価の結果
  - 今の管理 GUI（src/WASo-JP-harness/gui/README.md）のビューが、規格の要求をどこまで満たすか
- 重なる WAISO の調査：WAISO の調査とは重ならない。WAISO-Auth の調査では、design-standards.md が重なる。WASo-JP harness の調査では、visualization.md と oversight.md が重なる

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版。method.md のトピックの節を分割して、このファイルにした。トピックを依頼ごとの節に分割した。request-docs-mgmt-math.md の依頼を受けて、次の 4 個のトピックを追加した。<br>・docs-standards<br>・management-standards<br>・math-standards<br>・operator-gui |
