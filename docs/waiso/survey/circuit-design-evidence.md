# 回路の設計：出典の記録

[circuit-design.md](circuit-design.md) に記載した数値と主張の出典である。

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| ChipGPT の対象は 8 件のワークロードで、LLM（大規模言語モデル）は Verilog を記載する | [ChipGPT（arXiv 2305.14019 v4）](https://arxiv.org/abs/2305.14019) | 表 V、IV-A 節 | matmul、mux、3-8decoder、button、vecmat、addmulti tree、accumulator、simple CPU |
| ChipGPT は、シミュレーター、人間の修正、Design Compiler で検査する | 同上 | III-C 節、IV-A1 節 | 「Correct = Machine correct ,→Human correct」 |
| ChipGPT のコードの行数は HLS の 1/9.25、Chisel の 1/5.32 | 同上 | Finding 1 | 「decreased the code volume by 9.25 times compared to HLS and 5.32 times compared to Chisel」 |
| 複雑な回路で面積は 47 % 減った | 同上 | Finding 3 | 「reduced average area by 47% (0.53x)」 |
| 人間の修正は全てのワークロードで 10 行未満 | 同上 | Finding 5 | 「less than 10 lines of code needing correction for all workloads」 |
| AnalogCoder の対象は 24 件で、PySpice の Python を記載する | [AnalogCoder（arXiv 2405.14918 v2）](https://arxiv.org/abs/2405.14918) | 2 節、表 2 | Task 1〜24 |
| 検査は要求、動作点、DC スイープ、機能の 4 段 | 同上 | 3 節 | 「(1) requirement check, (2) simulation and operating point check, (3) DC sweep check, and (4) function check」 |
| pass@k の式 | 同上 | 4 節 Metrics | 「Pass@k = 1−(n−c k)/(n k)」 |
| AnalogCoder の $n$ は 15 か 30 | 同上 | 4 節 Metrics | 「we set n = 30; for fine-tuned GPT-3.5, GPT-4, and GPT-4o, n = 15」 |
| AnalogCoder は 20 件、GPT-4o（ライブラリーなし）は 15 件を解いた | 同上 | 表 3 | # Solved：20、15 |
| Pass@1 の平均は 66.1 % と 54.2 % | 同上 | 表 3 | Avg：66.1、54.2 |
| GPT-3.5 の Pass@1 の平均は Python で 21.4 %、SPICE で 13.9 % | 同上 | 表 4 | GPT3.5：21.4、GPT3.5 (SPICE)：13.9 |
| 生成が 3 回を超えると成功の確率が下がる | 同上 | 4 節 Attempt Times、図 7 | 「success probability significantly drops after the third attempt」 |
| LLM4EDA は LLM の使い方を 3 種類に分類した | [LLM4EDA（arXiv 2401.12224 v1）](https://arxiv.org/abs/2401.12224) | 要旨 | 「1) assistant chatbot, 2) HDL and script generation, and 3) HDL verification and analysis」 |
| 配置と配線への LLM の適用は少ない | 同上 | 6.2 節 | 「remains relatively unexplored」 |
| 設計規則をプロンプトに追加し、設計をタスクに分割する | 同上 | 6.4 節 3 | 「integrating design rules」「break down large design through task planning into sub-tasks」 |
| PCBSchemaGen は SKiDL の Python を記載し、KiCad の回路図になる | [PCBSchemaGen（arXiv 2602.00510 v2）](https://arxiv.org/abs/2602.00510) | 1 節 | 「SKiDL Python programs which compile into KiCad-compatible schematics, netlists, and PCB projects」 |
| 対象は 227 件 | 同上 | 要旨、表 2 | PCBBench 62、Open-Schematics-Eval 165 |
| 検証器は 5 層 | 同上 | 3.3 節 | L1 ERC、L1b、L2、L3、L4 |
| $n$ = 15、1 回の試行で LLM を最大 4 回呼ぶ | 同上 | 5 節 Protocol | 「n=15 trajectories, each with a total LLM-call budget of T=4」 |
| Gemma-4-31B は 81.3 %（難しいタスクで 47.1 %）、Circuitron は 41.9 %（10.2 %） | 同上 | 5.1 節、表 3 | 「Pass@1 reaches 81.3% overall (47.1% Hard), versus 41.9% (10.2% Hard)」 |
| GPT-5.4 は PCBBench で 94.0 %、Open-Schematics-Eval（OSE）で 79.3 % | 同上 | 表 3 | All：94.0、79.3 |
| 知識グラフなしで 26.8 %（難しいタスクで 2.0 %） | 同上 | 表 5 C1 | None：Hard 2.0、Ovr 26.8 |
| 合否だけのフィードバックで 57.7 %（11.8 %）、区分までで 60.4 %（13.3 %） | 同上 | 表 5 D1 | None (binary) 57.7、Weak 60.4 |
| 必要な部品だけで 78.0 %・約 18,000、全部品で 73.7 %・約 35,000 | 同上 | 表 7 | UCA 78.0 ∼18k、Full library 73.7 ∼35k |
| 11 モデルの平均の Pass@1 は 39.2 % から 65.6 % | 同上 | 表 4 | Overall T=1 39.2、T=4 65.6 |
| 技術者のラベルと κ = 0.91、誤った合格 6.7 %、誤った不合格 2.7 % | 同上 | 5.1 節 Verifier oracle trust | 「Cohen’s κ=0.91 vs. senior PCB-engineer blind labels; 6.7% FA」 |
| 誤った不合格の 75 % は ERC の拒みすぎ | 同上 | 5.1 節 | 「75% of FR is ERC over-rejection」 |
| ERC だけでは合格率が 10〜13 ポイント高い | 同上 | 5.2 節 Verifier-layer ablation | 「the 10–13pp gap measures ERC’s false-accept rate」 |
| 合格した回路図は ERC、DRC、設計審査を通る | 同上 | 3.3 節 | 「ERC, KiCad DRC, reference-design cross-check, and design-review-board sign-off」 |
| HWE-Bench は 300 件、データシート 2,914 件 | [HWE-Bench（arXiv 2603.18102 v1）](https://arxiv.org/abs/2603.18102) | 要旨 | 「300 board-level design tasks」「2,914 real IC datasheets」 |
| 検査は静的な規則と LTspice | 同上 | IV 節 | 「drive the LTspice engine」 |
| 静的な検査の平均 71.84 %、動的な検査の平均 58.65 % | 同上 | V-B 節 | 「drops from 71.84% in the static phase to 58.65%」 |
| 全体の正しさは最良で 8.15 % | 同上 | V-B 節、要旨 | 「the top-performing model achieved an overall pass rate of 8.15%」 |
| 意味の明らかなピン名は正確、多重化と冗長のピンで誤る | 同上 | V-C 節 | 「Multiplexed Pins」「Redundant Pins」 |
| ピンの数がコンテクストを過負荷にする | 同上 | V-C 節 | 「severe context cognition overload」 |
| ERC の検査の対象 | [KiCad 9 回路図エディター](https://docs.kicad.org/9.0/en/eeschema/eeschema.html) | Electrical rules checking | 「unconnected pins, unconnected hierarchical symbols, shorted outputs」 |
| ERC の質はピンの型の付け方で決定される | 同上 | Electrical rules checking | 「The quality of the ERC is directly related to the care taken in declaring electrical pin properties」 |
| ピンの型は 12 種類 | 同上 | Pin Electrical Types | Input から Unconnected までの表 |
| 電流を流して電圧を測定するピンは出力の型にする | 同上 | Pin Electrical Types | 「such a pin should have the Output pin type」 |
| 違反は理由のコメントを付けて除外できる | 同上 | Electrical rules checking | 「Exclude with comment」 |
| 参照指定は種類の文字と番号 | 同上 | Reference designators and symbol annotation | 「a letter indicating the type of component」 |
| 開始の番号はシートの番号の 100 倍か 1,000 倍 | 同上 | Annotation | 「the sheet number multiplied by 100 or 1000」 |
| マニュアルに「81346」と「60617」の語がない | 同上、[KiCad 9 PCB エディター](https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html) | 全文の検索 | 出現 0 回 |
| DRC は Board Setup の規則と回路図とのネットを検査する | [KiCad 9 PCB エディター](https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html) | Design rules checking | 「all pads are connected according to the netlist or schematic」 |
| カスタムの規則の制約の型 | 同上 | Custom design rules、Constraints の表 | clearance、creepage、track_width、annular_width |
| 名指す IPC の規格は出力の形式だけ | 同上 | 全文の検索 | IPC-2581、IPC-D-356 |
| 間隔の表は電圧 10 区分と条件 7 区分 | [KiCad 9 のソース（間隔）](https://gitlab.com/kicad/code/kicad/-/raw/9.0/pcb_calculator/calculator_panels/panel_electrical_spacing_ipc2221.cpp) | 42〜64 行のコメント | 「there are 10 voltage classes」 |
| 表の値（0.05、0.1、0.2、0.6、3.2、0.25、2.5、12.5 mm） | 同上 | clist の配列 | 0〜15 V、101〜150 V、301〜500 V の行 |
| 500 V を超えると 1 V ごとの値を追加する | 同上 | ElectricalSpacingUpdateData | 「spacing += spacing_extra * ( voltage - 500.0 )」 |
| 導体の幅の式と $k$ | [KiCad 9 のソース（幅）](https://gitlab.com/kicad/code/kicad/-/raw/9.0/pcb_calculator/calculator_panels/panel_track_width.cpp) | TWCalculateWidth のコメント | 「Imax = 0.048 * dT^0.44 * A^0.725 for external layer」 |
| 計算機は IPC-2221 の式を使用する | [KiCad 9 PCB 計算機](https://docs.kicad.org/9.0/en/pcb_calculator/pcb_calculator.html) | Track Width | 「It uses formulas from IPC-2221」 |
| ソースに IPC-2152 の言及がない | KiCad 9 のソース 2 本 | 全文の検索 | 「2152」の出現 0 回 |
| IPC-2221C は 2023 年 12 月で、2221B を置き換える | [IPC-2221C の目次](https://www.ipc.org/TOC/IPC-2221C-TOC.pdf) | 表紙、目次 | 「Supersedes: IPC-2221B November 2012」 |
| 2221C の区分は B1〜B5、A6〜A8 | 同上 | 目次 6.3.3.1.1〜6.3.3.1.8 | 「B4-External Conductors, Solder Mask」「B5-External Conductors, Coated」 |
| 逸脱は十分なデータがあれば認める | [IPC-2221B の目次と 1 節](https://www.ipc.org/TOC/IPC-2221B.pdf)、[IPC-2152](https://www.ipc.org/TOC/IPC-2152.pdf) | 1.4 節、1.3 節 | 「Deviation from a ‘‘shall‘‘ requirement may be considered if sufficient data is supplied」 |
| IPC-2152 は 2009 年 8 月の、導体の大きさを決定するガイド | [IPC-2152 の目次と 1 節](https://www.ipc.org/TOC/IPC-2152.pdf) | 1 節、1.1 節 | 「as a function of the current carrying capacity required and the acceptable conductor temperature rise」 |
| チャートは静止した空気と真空の環境ごと | 同上 | 目次 5.1、5.2 | Still Air、Vacuum/Space |
| IPC-7351B は 2010 年 6 月 | [IPC-7351B の目次](https://www.ipc.org/TOC/IPC-7351B.pdf) | 表紙 | June 2010 |
| IPC-7352 は 2023 年 5 月のガイドライン | [IPC-7352 の目次と 1 節](https://www.ipc.org/TOC/IPC-7352-TOC.pdf) | 表紙、1 節 | 「Generic Guideline for Land Pattern Design」 |
| IPC-7352 の目次の項目 | 同上 | 目次 | Density Levels、Courtyard Determination、Naming Convention、Land Pattern Quality Validation |
| 放熱、衝撃と振動は考慮の外 | 同上 | 1 節 Note 3、Note 5 | 「Heat dissipation aspects have not been considered in this guideline」 |
| 変更を社内のドキュメントに記録するよう勧める | 同上 | 1 節 | 「document the modifications to the IPC-7352 content in corporate command media」 |
| KLC はガイドラインで、例外はチームが決定する | [KLC のリポジトリー](https://gitlab.com/kicad/libraries/klc) | content/_index.adoc | 「a set of guidelines, rather than rules」 |
| F5.3 のコートヤードの間隔 | 同上 | F5.3 | 「clearance is 0.25mm. This shrinks to 0.15mm for parts smaller than 1.5mm」 |
| F7.5 のアニュラーリング | 同上 | F7.5 | 「at least 0.15mm (IPC-2221)」 |
| F6.3 は 7351C と 7352 を挙げる | [KLC のリポジトリー](https://gitlab.com/kicad/libraries/klc) | F6.3 | 「IPC-7352 does not specify a radius, but this IPC-7351C recommendation is a good starting point.」 |
| Circuitron は推論時のプロンプトの方式 | [PCBSchemaGen（arXiv 2602.00510 v2）](https://arxiv.org/abs/2602.00510) | 要旨 | 「a Circuitron-style inference-time prompting baseline」 |
| F4.2 の向き | [KLC のリポジトリー](https://gitlab.com/kicad/libraries/klc) | F4.2 | 「Pin 1 is located in the upper left corner (IPC-7351)」 |
| S6.1 の接頭辞は 32 個 | 同上 | layouts/shortcodes/refdes.html | A から Z までの 32 行 |
| S4.1 の根拠は IEC-60617 | 同上 | S4.1 | 「pin origin must lie on a grid node (IEC-60617)」 |
| KLC の規則のページは 78 個 | 同上 | content/symbol、footprint、general | 2026-10-04 のコミットで計数した |
| 36 個の規則に検査のスクリプトがある | [kicad-library-utils](https://gitlab.com/kicad/libraries/kicad-library-utils) | klc-check/rules_symbol、rules_footprint | ファイル名の規則 ID を計数した |
| 81346-2 は固有の機能でクラスを分け、文字のコードを付ける | [IEC 81346-2:2019 のプレビュー](https://www.vde-verlag.de/iec-normen/preview-pdf/info_iec81346-2%7Bed2.0%7Db.pdf) | 1 節、序文 | 「establishes classification schemes with defined object classes and their associated letter codes」 |
| コードは一般の型の指定に単独で使用できる | 同上 | 序文 | 「used ”stand-alone” as a generic type designation」 |
| クラスは定義だけで決定する | 同上 | 序文 | 「Any class is defined by its definition only.」 |
| IEC 60617 はデータベースで、1,500 個以上の図記号を有する | [IEC 60617 DB](https://webstore.iec.ch/en/publication/2723) | 要旨 | 「contains more than 1500 graphical symbols」 |
| 記号は形と機能で分類して引ける | 同上 | 要旨 | 「classified views by shape and function」 |

## 経緯

- 2026-11-21：docs/waiso/requirements.md、docs/organize/formalization.md、docs/society/formalization.md を参照した。
- 論点 1 は、手掛かりの AnalogCoder、ChipGPT、LLM4EDA に加え、検索で発見した PCBSchemaGen と HWE-Bench の本文で調査した。arXiv の PDF を curl で取得し、PyMuPDF で参照した。SchGen、pcbGPT、OmniSch は検索の結果に出たが、参照していない。
- 論点 2 は、KiCad 9 のマニュアル 3 冊、計算機のソース 2 本、KLC のリポジトリーで調査した。IPC の規格の本文は有料なので、IPC が公開する目次と 1 節を参照した。klc.kicad.org は HTTP 403 を返したので、GitLab のリポジトリーを参照した。
- 間隔の表の区分の数が、KiCad（7 個）と IPC-2221C の目次（8 個）で違うことに気付いた。値の比較は、確認する点の表に移した。
- 論点 3 は、KiCad のマニュアル、KLC、IEC 81346-2:2019 のプレビュー、IEC 60617 DB の販売ページで調査した。81346-2 の Table 2 と Table 3 はプレビューに含まれず、クラスのコードの値は記載しなかった。KiCad の issue 12079 は検索の結果で確認しただけで、参照していない。
- レビュー 17 を 4 回受けた。G-3 と、LLM4EDA の年の指摘には反論し、ジャッジが認めた。ほかの指摘は修正した。4 回目の後、レビューは確認待ちになった。
