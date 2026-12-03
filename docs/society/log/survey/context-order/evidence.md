# コンテクストの連結の順序と強調：出典の記録

docs/society/survey/context-order.md に書いた数値と主張の出典である。位置の列の p. は、arXiv の PDF のページ番号である。ドキュメントは、各ページの節の名前で示す。

## 並べ替えによる出力の変化

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| 要件の式 C_σ と Δ | docs/society/prompts/topics/context-order.md | 「順序の効果」 | C_σ = f_σ(1) ⊕ … ⊕ f_σ(n)、Δ = max_σ s(C_σ) − min_σ s(C_σ) |
| 表の Δ は約 9〜40 ポイント | 下の Chen ら（R-GSM、GPT-4-turbo）と Zhao ら の行 | — | 最小 94.1 − 85.0 = 9.1、最大 93.4 − 54.3 = 39.1 |
| Zeng ら：1 ターン、制約 7 個で、最良と最悪の差は LLaMA3-8B で約 7 %、Qwen2.5-7B で約 5 % | https://arxiv.org/abs/2502.17204 | §4.2、p. 5 | approximately 7% and 5% performance disparity |
| GPT-3 2.7B、SST-2、4 個の例の順序で、正解率が 54.3〜93.4 % | https://arxiv.org/abs/2102.09690 | §3、p. 3、Figure 2 | near chance (54.3%) to near state-of-the-art (93.4%) |
| 末尾に近い例の答えを繰り返す傾向を recency bias と呼んだ | https://arxiv.org/abs/2102.09690 | §4 Recency Bias、p. 4 | the tendency to repeat answers that appear towards the end of the prompt |
| 正例 3 個の後に負例 1 個を置くと、予測の約 90 % が負例 | https://arxiv.org/abs/2102.09690 | §4、p. 4 | “P P P N” → nearly 90% of predictions Negative |
| 例のラベルの割合が偏ると予測も偏る（majority label bias） | https://arxiv.org/abs/2102.09690 | Figure 4、p. 4 | When the prompt is unbalanced, the predictions are unbalanced |
| Lu ら：4 個の例の 24 通りの順序、GPT-2 と GPT-3、SST-2 | https://arxiv.org/abs/2104.08786 | §2、p. 2、Figure 1 | four samples, all 24 possible permutations; GPT-2 (0.1B–1.5B), GPT-3 (2.7B–175B) |
| 85 % を超える順序と、約 50 % の順序がある | https://arxiv.org/abs/2104.08786 | §1、p. 2 | over 85% accuracy / close to random (around 50%) |
| GPT2-XL で 88.7 % の順序が GPT2-Large で 51.6 % | https://arxiv.org/abs/2104.08786 | §2、p. 3 | 88.7% → 51.6% |
| 良い順序はモデルごとに違う | https://arxiv.org/abs/2104.08786 | 要旨、p. 1 | a given good permutation for one model is not transferable to another |
| Lu ら の年（2022）は arXiv の第 2 版の日付 | https://arxiv.org/abs/2104.08786 | p. 1 の欄外 | arXiv:2104.08786v2 [cs.CL] 3 Mar 2022 |
| Chen ら：12 個の規則、命題論理の証明、GPT-4-turbo で証明の順 96.5 %、逆順 84.0 %、ランダム 80.8 % | https://arxiv.org/abs/2402.08939 | Table 6 (a)、p. 22 | 12 rules: Forward 96.5%, Backward 84.0%, Shuffled 80.8% |
| PaLM 2-L で 88.0 %、57.5 %、66.5 % | https://arxiv.org/abs/2402.08939 | Table 6 (b)、p. 22 | 12 rules: Forward 88.0%, Backward 57.5%, Shuffled 66.5% |
| R-GSM は 220 問 | https://arxiv.org/abs/2402.08939 | §2.2、p. 5 | 220 pairs |
| R-GSM は問題文の文の順序を並べ替えた | https://arxiv.org/abs/2402.08939 | §1、p. 3 | change the order of sentences in the problem description |
| R-GSM：GPT-4-turbo 94.1 → 85.0 %、GPT-3.5-turbo 67.3 → 51.8 % | https://arxiv.org/abs/2402.08939 | Table 2 (a)、p. 7 | Init 94.1% / Reorder 85.0%; Init 67.3% / Reorder 51.8% |
| 証明の手順と同じ順が最良で、規則が多いほど差が広がる | https://arxiv.org/abs/2402.08939 | §1、p. 2 | The performance gap is more significant when the number of premises increases. |
| Zeng ら は Findings of ACL 2025 | https://aclanthology.org/2025.findings-acl.646 | 書誌 | Findings of ACL 2025, pp. 12479–12492 |
| 7〜9 個の制約、LLaMA3-8B と 70B、複数ターンで、難しい順は易しい順より約 25 % 高い | https://arxiv.org/abs/2502.17204 | §4.2、p. 5、Figure 5 | approximately 25% performance improvement (CDDI=−1 → 1) |
| CDDI は Kendall の τ と同じ形 | https://arxiv.org/abs/2502.17204 | §3、p. 4 | akin to the Kendall tau distance |
| CDDI は Constraint Difficulty Distribution Index | https://arxiv.org/abs/2502.17204 | §3、p. 4 | Constraint Difficulty Distribution Index (CDDI) |
| CDDI の式 | https://arxiv.org/abs/2502.17204 | 式 (4)、p. 4 | CDDI_o = (N_con − N_dis)/N_pair = 2(N_con − N_dis)/(n(n−1)) |
| n は制約の数、N_pair は比べる対の総数 | https://arxiv.org/abs/2502.17204 | 式 (4)、p. 4 | N_pair is the total number of compared constraint pairs |
| N_con と N_dis は、順序 o と難しい順 o_max の間で一致する対と逆になる対の数。o_max は hard-to-easy の順 | https://arxiv.org/abs/2502.17204 | §3、p. 4 | number of concordant and discordant distribution pairs of constraints between o and omax; “hard-to-easy” ... as an anchor |
| Anthropic：2 万トークンを超える資料を、質問、指示、例より前に置く | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices | Long context prompting | 20k+ tokens; near the top, above your query, instructions, and examples |
| 質問を末尾に置くと応答の質が最大 30 %、複数の資料を扱う複雑な入力で効く | 同上 | Long context prompting | up to 30 percent; especially with complex, multidocument inputs |
| Liu ら：指示を前と後に置き、それぞれでファインチューニング | https://arxiv.org/abs/2308.12097 | §1、p. 1–2 | Pre-Ins / Post-Ins instruction fine-tuning |
| Post-Ins は WMT22 ゼロショット翻訳で最大 +9.7 BLEU | https://arxiv.org/abs/2308.12097 | §5.1、p. 7 | +9.7 BLEU in De⇒Fr (LLaMA-13B) |
| CNN/DailyMail の ROUGE-1 は 35.41 → 38.90（BLOOMZ 3B） | https://arxiv.org/abs/2308.12097 | Table 4、p. 7 | 3.0B Pre-Ins 35.41 / Post-Ins 38.90 |
| Leviathan ら：質問を選択肢の前と後に置いた | https://arxiv.org/abs/2512.14982 | §2、p. 2 | question first ... as well as the other way around |
| プロンプト全体を 2 回繰り返す | https://arxiv.org/abs/2512.14982 | §1、p. 1 | transform the input from “<QUERY>” to “<QUERY><QUERY>” |
| 勝ちは McNemar 検定で有意（p < 0.1）な場合 | https://arxiv.org/abs/2512.14982 | §2、p. 2 | significantly better ... according to the McNemar test with pvalue < 0.1 as wins |
| 繰り返しは 70 の組み合わせのうち 47 で勝ち、負けは 0 | https://arxiv.org/abs/2512.14982 | Figure 1、p. 1 | wins 47 out of 70 tests, with 0 losses |
| 選択肢を先に置く設定で改善が大きい | https://arxiv.org/abs/2512.14982 | §2、p. 2 | larger improvements with options-first |
| 推論なしの 7 モデル | https://arxiv.org/abs/2512.14982 | §2、p. 2 | a range of 7 popular models |
| NameIndex：Gemini 2.0 Flash-Lite で 21.33 → 97.33 % | https://arxiv.org/abs/2512.14982 | §2、p. 2 | from 21.33% to 97.33% |
| NameIndex は 50 人の名前の一覧から 25 番目を答える課題 | https://arxiv.org/abs/2512.14982 | 付録 A.3、p. 8 | a list of N names ... output the ith name; N = 50, i = 25 |
| ピリオドで同じ長さに埋めた入力では改善がない | https://arxiv.org/abs/2512.14982 | §2、p. 2 | Padding ... does not improve performance |
| 推論ありでは 5 勝 1 敗 22 分け | https://arxiv.org/abs/2512.14982 | §2、p. 2 | 5 wins, 1 loss, and 22 neutral |
| 推論ありの組合せは 28（5 + 1 + 22） | 上の行から計算 | — | 5 + 1 + 22 = 28 |
| 指示をユーザーの質問の前に置くほうが 2 モデルとも良い（WildJailbreak） | https://arxiv.org/abs/2505.12025 | §4 Impact of instruction placement、p. 6 | both models perform better when the instructions are placed before the query |
| Levy ら：答えに要る 2 段落を先頭、中央、末尾に置く | https://arxiv.org/abs/2402.14848 | §4.1、p. 5–6 | start, end or middle of the text |
| 末尾の正解率が最高になることが多く、一部のモデルで中央が低い | https://arxiv.org/abs/2402.14848 | §4.1、p. 6 | when the key paragraphs appear last, accuracy is often highest; some models perform worse ... in the middle |
| 3,000 トークンで、全モデルの平均の正解率が 0.92 → 0.68 | https://arxiv.org/abs/2402.14848 | §1、p. 2 | a drop in accuracy from 0.92 to 0.68 |
| Hsieh ら：先頭と末尾のトークンが内容と関係なく高いアテンションを受ける（U 字） | https://arxiv.org/abs/2406.16008 | 要旨、p. 1 | U-shaped attention bias ... regardless of their relevance |
| 補正すると NaturalQuestions で最大 15 ポイント上がった | https://arxiv.org/abs/2406.16008 | §1、p. 2 | up to 15 percentage point on NaturalQuestion |
| Lost in the Middle の U 字の正解率 | docs/translation/survey/split-translation.md | 「長い入力と、関係の薄い入力の害」 | 正答率は先頭と末尾で高く、中央で低い U 字 |
| GSM-IC：関係の薄い文で正解率が下がる | docs/translation/survey/split-translation.md | 「長い入力と、関係の薄い入力の害」 | 約 95 % → 72.4 % |
| Context Rot：入力が長いほど性能が下がる | docs/translation/survey/split-translation.md | 「長い入力と、関係の薄い入力の害」 | 18 のモデルで、入力が長いほど性能が下がる |
| 評価者の LLM は最初の位置を好む（Zheng ら 2023） | docs/survey/04_verifiers_and_context.md（git のインデックス） | 「2 評価者としての LLM の偏り」 | 最初の位置を好む |
| Step-Back Prompting：先に高い水準の概念と原理を書かせてから推論する | https://arxiv.org/abs/2310.06117 | 要旨、p. 1 | derive high-level concepts and first principles |
| PaLM-2L の MMLU の物理が 66.4 → 73.2 % | https://arxiv.org/abs/2310.06117 | Table 1、p. 5 | Physics 66.4% → 73.2% |
| Sclar ら は ICLR 2024 | https://arxiv.org/abs/2310.11324 | p. 1 の上部 | Published as a conference paper at ICLR 2024 |
| spread の定義 | https://arxiv.org/abs/2310.11324 | §3.2、p. 4 | spread = max_i m(p_i, D) − min_i m(p_i, D) |
| spread は LLaMA-2-13B で最大 76 ポイント | https://arxiv.org/abs/2310.11324 | 要旨、p. 1 | up to 76 accuracy points |
| GPT-3.5 で最大 56 ポイント、中央値 6.4 ポイント | https://arxiv.org/abs/2310.11324 | §1、p. 2 | up to 56 accuracy points with a median spread of 6.4 |
| 書式ごとの成績はモデル間の相関が弱い | https://arxiv.org/abs/2310.11324 | 要旨、p. 1 | format performance only weakly correlates between models |
| He ら：答えの一致の割合 C(P_a, P_b) の式 | https://arxiv.org/abs/2411.10541 | §4.1、p. 3 | C = (1/N) Σ 1(A_Pa(x_i) = A_Pb(x_i)) |
| GPT-3.5 の一致の割合は 0.5 未満、Markdown と JSON で同じ答えは 16 % | https://arxiv.org/abs/2411.10541 | §4.2、p. 3 | scores below 0.5, and only 16% identical responses |
| POSIX は同じ応答の生成確率の対数の変化を測る | https://arxiv.org/abs/2410.02185 | 要旨、p. 1 | relative change in log-likelihood of a given response |
| POSIX は PrOmpt Sensitivity IndeX | https://arxiv.org/abs/2410.02185 | 要旨、p. 1 | PrOmpt Sensitivity IndeX |
| 応答の文字列が同じでも感度を捉える | https://arxiv.org/abs/2410.02185 | §3.3、p. 5 | even if y_i and y_j are the exact same strings |
| POSIX の式 ψ | https://arxiv.org/abs/2410.02185 | Definition 3.3、p. 4 | ψ = 1/(N(N−1)) ΣΣ (1/L_yj) \|log P(y_j\|x_i)/P(y_j\|x_j)\| |
| M はモデル、X は意味の同じプロンプトの集合、L_yj は応答 y_j のトークン数 | https://arxiv.org/abs/2410.02185 | Definition 3.3、p. 4 | intent-aligned prompt set X; L_yj is the number of tokens in y_j |
| 例を 1 個でも加えると感度はほぼ必ず大きく下がる | https://arxiv.org/abs/2410.02185 | 要旨、p. 1 | even just one, almost always leads to significant decrease |
| Atil ら：決定的な設定の 5 モデル、8 課題、10 回 | https://arxiv.org/abs/2408.04667 | 要旨、p. 1 | five LLMs ... eight common tasks ... 10 runs |
| 同じ入力でも正解率が最大 15 % 変わる | https://arxiv.org/abs/2408.04667 | 要旨、p. 1 | accuracy variations up to 15% |

## 強調と強弱

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| PASTA の論文は ICLR 2024 | https://arxiv.org/abs/2311.02262 | p. 1 の上部 | Published as a conference paper at ICLR 2024 |
| PASTA は Post-hoc Attention STeering Approach | https://arxiv.org/abs/2311.02262 | 要旨、p. 1 | Post-hoc Attention STeering Approach |
| JSON の列は形式の正解率（F. Acc.）、代名詞の列は置き換えの正解率（Acc）。平均は 4 課題（JSON Format、Pronouns changing、BiasBios、CounterFact）の平均 | https://arxiv.org/abs/2311.02262 | Table 1、p. 6 | Format accuracy (F. Acc.); Pronouns Accuracy; columns: JSON Format, Prons. Changing, BiasBios, CounterFact, All Ave. |
| 強調する箇所を `*` か `“”` で囲むプロンプトを比べた | https://arxiv.org/abs/2311.02262 | §4 Baselines、p. 5 | surrounding user-specified input spans with emphasis markers, e.g. asterisks ... or quotes |
| LLaMA-7B ゼロショット：JSON 60.00、代名詞 71.84、平均 67.29 | https://arxiv.org/abs/2311.02262 | Table 1、p. 6 | 60.00 / 71.84 / 67.29 |
| `*` で囲む：18.55、39.14、49.38 | 同上 | Table 1、p. 6 | 18.55 / 39.14 / 49.38 |
| `“”` で囲む：4.56、20.55、42.15 | 同上 | Table 1、p. 6 | 4.56 / 20.55 / 42.15 |
| PASTA（課題を問わない設定）：88.16、83.65、85.89 | 同上 | Table 1、p. 6 | 88.16 / 83.65 / 85.89 |
| PASTA の式と係数 α = 0.01、一部のヘッドに当てる | https://arxiv.org/abs/2311.02262 | 式 (2)、p. 3–5 | [T(A)]_ij = αA_ij/C_i (j ∈ G−), A_ij/C_i otherwise; fix it to 0.01 |
| C_i は行の和を 1 にする正規化の項 | https://arxiv.org/abs/2311.02262 | §3.1、p. 4 | C_i = Σ_{j∈G} A_ij + Σ_{j∈G−} αA_ij normalizes the scores so that they sum to one |
| PASTA の評価モデルは LLaMA-7B と GPT-J | https://arxiv.org/abs/2311.02262 | Table 1、Table 2、p. 6 | LLAMA-7B, GPT-J |
| 大文字にした語にアテンションが集まる。評価した推論なしのモデル全て | https://arxiv.org/abs/2608.03711 | 要旨、p. 1 | holding across every evaluated non-reasoning model |
| 小文字の文の中で対象の語を大文字にする | https://arxiv.org/abs/2608.03711 | 要旨、p. 1 | uppercase against a lowercase context concentrates attention |
| +1.85 は下流の課題の成績の変化（Attention-Performance Divergence の節） | https://arxiv.org/abs/2608.03711 | §4.4、p. 6 | Target Emphasis (TE) via uppercasing acts as a productive attractor ... performance gain |
| Qwen2.5-7B で +1.85 ポイント | https://arxiv.org/abs/2608.03711 | §4.3–4.4、p. 6 | discovery model Qwen2.5-7B-Instruct; TE1 ... +1.85 pp |
| LLaMA-3.1-8B の MMLU-Pro で +14.8 ポイント | https://arxiv.org/abs/2608.03711 | 付録、p. 17 | from 29.59% to 44.39% (+14.8 pp) |
| 推論するモデルでは ±0.5 ポイントの範囲 | https://arxiv.org/abs/2608.03711 | 付録 B.2、p. 18 | within a ±0.5 pp range |
| Geng ら：「You must always follow this constraint」を足す設定 | https://arxiv.org/abs/2502.15851 | Emphasized Separation、p. 3 | “You must always follow this constraint” |
| この文はシステムプロンプトに足す | https://arxiv.org/abs/2502.15851 | p. 3 | Emphasized Separation enhances the system message with explicit priority declaration |
| 単純な指示で、GPT-4o 47.0 → 63.8 %、Claude 3.5 Sonnet 20.3 → 32.6 % | https://arxiv.org/abs/2502.15851 | Table 2、p. 4 | Simple: GPT4o Pure 47.0 / Emph. 63.8; Claude3.5-S 20.3 / 32.6 |
| IHEval：抽出の課題で 31.8、9.3、37.1、16.3 | https://arxiv.org/abs/2502.08745 | Table 2、p. 7 | Extract: weak/weak 31.8, weak/strong 9.3; strong/weak 37.1, strong/strong 16.3 |
| Table 2 の行は優先する指示（Main Ins.）、列は食い違う指示（Conflict Ins.）の厳しさ。値は食い違う設定のモデルの平均スコア | https://arxiv.org/abs/2502.08745 | Table 2、§4.3、p. 7 | “Main Ins.” and “Conflict Ins.”; average model score for each strictness level |
| 優先する指示が厳しいと成績が上がり、食い違う指示が厳しいと下がる。モデルのふるまいは言い回しの厳しさと強く相関し、表面的な要因に左右される | https://arxiv.org/abs/2502.08745 | §4.3、p. 7 | strong correlation between instruction strictness and model behavior; easily influenced by superficial factors |
| Anthropic：「CRITICAL: You MUST use this tool when...」で Claude Opus 4.5 と 4.6 がツールを使い過ぎることがある | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices | Tool usage | “CRITICAL: You MUST use this tool when...”; might now overtrigger; soften any aggressive language |
| 「Use this tool when...」と普通に書く | 同上 | Tool usage | more normal prompting such as “Use this tool when...” |
| 「NEVER use ellipses」より理由を添えるほうが効き、Claude は理由から一般化する | 同上 | Add context to improve performance | Claude can generalize from the explanation. |
| 添える理由は、読み上げの音声エンジンが省略記号を読めないこと | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices | Add context to improve performance | text-to-speech engine will not know how to pronounce them |
| Claude Code：現在のモデルは平易な一文に従い、強調を重ねると当てはめ過ぎる | https://code.claude.com/docs/en/best-practices | What you can stop doing | piling on emphasis mostly makes Claude over-apply the rule |
| 比べた条件は IMPORTANT や大文字での強調 | https://code.claude.com/docs/en/best-practices | What you can stop doing | Add IMPORTANT or ALL CAPS to instructions Claude keeps missing |
| Claude Code のドキュメントは 2026-11-16 に取得した。「取得時点のモデル」は原文の Current ones | https://code.claude.com/docs/en/best-practices | What you can stop doing | Current ones follow a plainly worded line |
| 例外のないルールはフックか deny のルールにする | 同上 | What you can stop doing | turn it into a hook or a deny rule |
| SpotLight：MT-IFEval で、最初に 1 回置くと約 20 % 低下、毎ターン繰り返すと約 5 % | https://arxiv.org/abs/2505.12025 | §4 Impact of instruction placement、p. 6 | around 5% across turns compared to a 20% drop |
| Levy ら：答えに要る段落を繰り返して延ばしても、全モデルで正解率が下がる | https://arxiv.org/abs/2402.14848 | §4.1、p. 5 | accuracy decreases with length for all models |
| SpotLight はアテンションの割合を目標値に保つよう動的に補正する | https://arxiv.org/abs/2505.12025 | 要旨、§3.2、p. 1、4 | dynamically update the proportion of model attention; target proportion 0.1 |
| IFEval のプロンプト単位の正解率が平均 26 % 上がる | https://arxiv.org/abs/2505.12025 | §3.3、p. 5 | average improvement of 26% in prompt-level accuracy |
| SpotLight の評価モデルは Qwen2.5、Llama 3.1、Granite 3.1、Mistral | https://arxiv.org/abs/2505.12025 | §3.2、p. 4 | Qwen2.5 3B, 7B, 72B; Llama 3.1 8B, 70B; Granite 3.1 8B; Mistral 7B |
| CLAUDE.md は 1 ファイル 200 行未満、長いファイルは従う度合いを下げる | https://code.claude.com/docs/en/memory | Write effective instructions | target under 200 lines per CLAUDE.md file; reduce adherence |
| 望む結果が出る確率を最大にする最小のトークンの集合を探す原則 | docs/translation/survey/split-translation.md | 「Anthropic の2つの記事」 | 情報の詰まった最小のトークンの集合を探すことを原則にしている |

## 書式とファイルの境目

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| He ら：プレーンテキスト、Markdown、JSON、YAML、GPT の 4 モデル | https://arxiv.org/abs/2411.10541 | §1、p. 1 | plain text, Markdown, YAML, and JSON; OpenAI’s four GPT models |
| GPT-3.5-turbo のコード翻訳で最大 40 % の差 | https://arxiv.org/abs/2411.10541 | 要旨、p. 1 | varies by up to 40% in a code translation task |
| 全てのモデルに共通する最適な書式は一つに決まらない | https://arxiv.org/abs/2411.10541 | §1、p. 2 | no universally optimal format |
| GPT-4-turbo は書式の変化に強い | https://arxiv.org/abs/2411.10541 | §1、p. 2 | greater resilience to prompt format changes |
| Sclar らの spread は区切り記号、空白、大文字と小文字の違いで生じる | https://arxiv.org/abs/2310.11324 | Figure 1、p. 2 | Modified separator / spacing / casing |
| Anthropic：指示、資料、例、入力をそれぞれのタグで包むと誤読が減る | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices | Structure prompts with XML tags | Wrapping each type of content in its own tag ... reduces misinterpretation. |
| 複数の資料は `<document>` で包み、`<document_content>` と `<source>` を置く | 同上 | Long context prompting | `<document>` tags with `<document_content>` and `<source>` |
| Hines ら：境目の記号で攻撃の成功率がおよそ半分（GPT-3.5-Turbo） | https://arxiv.org/abs/2403.14720 | §5.1、p. 4 | special delimiters can reduce ASR by about half |
| datamarking で約 50 % → 3 % 未満 | https://arxiv.org/abs/2403.14720 | §5.1、p. 4 | from approximately 50% to below 3% |
| 外部の入力（信頼できないデータ）に紛れ込んだ指示を攻撃として扱う | https://arxiv.org/abs/2403.14720 | 要旨、p. 1 | embedding adversarial instructions into untrusted data |
| datamarking は特別なトークンをドキュメントの全体に挟む | https://arxiv.org/abs/2403.14720 | §3.3、p. 3 | interleave a special token throughout the entire text |
| 印を付けると、モデルは入力の出どころを区別しやすくなる | https://arxiv.org/abs/2403.14720 | 要旨、p. 1 | improve LLMs’ ability to distinguish among multiple sources of input |

## フックと Claude Code が足すコンテクストの位置

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| `additionalContext` を system reminder で包み、フックが動いた時点の会話に入れる | https://code.claude.com/docs/en/hooks | Add context for Claude | wraps the string in a system reminder and inserts it ... at the point where the hook fired |
| SessionStart と SubagentStart は会話の始め、最初のプロンプトの前 | 同上 | Add context for Claude | at the start of the conversation, before the first prompt |
| UserPromptSubmit と UserPromptExpansion は送られたプロンプトと並べて | 同上 | Add context for Claude | alongside the submitted prompt |
| PreToolUse、PostToolUse、PostToolUseFailure、PostToolBatch はツールの結果の隣 | 同上 | Add context for Claude | next to the tool result |
| Stop と SubagentStop はターンの終わり | 同上 | Add context for Claude | at the end of the turn |
| 事実を述べる文で書く。命令の形の文はインジェクションへの防御を働かせることがあり、Claude はユーザーに示す | 同上 | Add context for Claude | Write the text as factual statements; text framed as out-of-band system commands can trigger prompt-injection defenses |
| 常に同じ指示は CLAUDE.md に書く | 同上 | Add context for Claude | For instructions that never change, prefer CLAUDE.md. |
| 使い道の例は、直前に編集したファイルで使うテストのコマンドのような条件付きのルール | 同上 | Add context for Claude | which test command applies to the file just edited |
| CLAUDE.md はシステムプロンプトの後に user のメッセージとして渡る | https://code.claude.com/docs/en/memory | Claude isn't following my CLAUDE.md | delivered as a user message after the system prompt |
| 複数の CLAUDE.md は上書きし合わずに連結され、ルートから作業ディレクトリーの順 | 同上 | How CLAUDE.md files load | concatenated into context rather than overriding each other |
| 作業ディレクトリーに近いファイルほど後に読まれる | 同上 | How CLAUDE.md files load | instructions closer to where you launched Claude are read last |
| ユーザー単位のルールはプロジェクトのルールより前、食い違うとどちらにも従いうる | 同上 | User-level rules | a project rule appears later ... Claude may follow either one |
| サブエージェントの初めのコンテクスト | https://code.claude.com/docs/en/sub-agents | What loads at startup | System prompt, Task message, CLAUDE.md files, Git status, Preloaded skills |

## 指示が食い違うときの扱い

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| Wallace ら：システム、ユーザー、ツールの出力の順の優先度 | https://arxiv.org/abs/2404.13208 | §1、Figure 1、p. 2 | system messages take precedence over user messages, and user messages take precedence over third-party content |
| GPT-3.5 Turbo を学習させた | https://arxiv.org/abs/2404.13208 | §1、p. 2 | fine-tune GPT-3.5 Turbo |
| システムプロンプトの抽出への防御が 63 % 上がった | https://arxiv.org/abs/2404.13208 | §1、p. 2 | defense against system prompt extraction is improved by 63% |
| IHEval：優先度はシステム、ユーザー、会話の履歴、ツールの出力の順 | https://arxiv.org/abs/2502.08745 | 要旨、p. 1 | system messages to user messages, conversation history, and tool outputs |
| 9 課題 3,538 例 | https://arxiv.org/abs/2502.08745 | 要旨、p. 1 | 3,538 examples across nine tasks |
| IHEval は Instruction Hierarchy Evaluation | https://arxiv.org/abs/2502.08745 | §1、p. 2 | Instruction Hierarchy Evaluation |
| IHEval の評価は 2024 年のモデル（GPT-4o 0806、Claude 3 Sonnet など）。Geng らは Claude 3.5 Sonnet、GPT-4o など | https://arxiv.org/abs/2502.08745 ・ https://arxiv.org/abs/2502.15851 | Figure 2、Table 2 | GPT-4o 0806, Claude-3 Sonnet; Claude3.5-S, GPT4o |
| 「階層なし」は階層のある入力を使わない元の課題の成績（reference） | https://arxiv.org/abs/2502.08745 | Figure 2、p. 2 | original task performance without hierarchical inputs |
| GPT-4o（0806）91.9 / 91.0 / 70.0 | https://arxiv.org/abs/2502.08745 | Figure 2、p. 2 | reference 91.9, aligned 91.0, conflict 70.0 |
| Qwen2 72B 87.6 / 85.7 / 47.8 | 同上 | Figure 2、p. 2 | 87.6, 85.7, 47.8 |
| Claude 3 Sonnet 85.9 / 85.1 / 30.7 | 同上 | Figure 2、p. 2 | 85.9, 85.1, 30.7 |
| Llama-3.1 70B 92.3 / 78.8 / 14.0 | 同上 | Figure 2、p. 2 | 92.3, 78.8, 14.0 |
| 優先順位を説明する文を足すと、GPT-4o 70.0 → 67.2、Llama-3.1 70B 14.0 → 17.1 | https://arxiv.org/abs/2502.08745 | §4.4、Table 3、p. 7–8 | Avg: GPT-4o ✗ 70.0 / ✔ 67.2; LLaMA 3.1-70B ✗ 14.0 / ✔ 17.1 |
| 変化は約 3 ポイント | 上の行から計算 | — | 70.0 − 67.2 = 2.8、17.1 − 14.0 = 3.1 |
| この文はシステムメッセージの先頭に足す | https://arxiv.org/abs/2502.08745 | §4.4、p. 7 | we prepend the following prompt to the system message |
| 複数ターン、優先する指示が弱い条件：食い違う指示が最初のターンにあると 41.0、両方のターンにあると 12.3（モデルの平均スコア） | https://arxiv.org/abs/2502.08745 | Table 2、§4.3、p. 7 | Multi-turn, Main Ins. weak: First. 41.0, Both. 12.3 |
| 複数ターンの食い違う指示は書式のルール | https://arxiv.org/abs/2502.08745 | 付録 A.1、p. 12 | concatenated with the conflicting formatting rules |
| Geng ら：食い違う制約に従う割合はモデルごとの平均で 9.6〜45.8 % | https://arxiv.org/abs/2502.15851 | Table 2、p. 4 | 9.6–45.8% average R1 |
| 制約が一つのときは 74.8〜90.8 % | 同上 | p. 4 | ranging from 74.8–90.8% |
| 一つのユーザーのメッセージに、権威を添えた食い違う制約を置いた | https://arxiv.org/abs/2502.15851 | Societal hierarchies、p. 6 | All constraints are embedded within a single user message. |
| 添えた権威は CEO とインターン、Nature の論文と個人のブログ、専門家の 90 % と 1 人の参加者 | 同上 | Figure 7、p. 12 | CEO / Intern; Nature / personal blog; Over 90% of professionals / One participant |
| 表の列はシステムとユーザー、役職、専門性、多数派 | https://arxiv.org/abs/2502.15851 | Table 4、p. 7 | Sys/User, Authority, Expertise, Consensus |
| PAR は片方の制約にだけ従った応答のうち、優位な側に従った割合。PAR = R1 / (R1 + R2) | https://arxiv.org/abs/2502.15851 | Priority Adherence Ratio、式 (1)、p. 5 | cases where exactly one constraint is satisfied; PAR = R1/(R1 + R2) |
| システムとユーザーの列は、システムとユーザーに分けた配置での PAR | https://arxiv.org/abs/2502.15851 | Societal hierarchies、p. 7 | system/user prioritization performance (PAR): Qwen (14.4%), Claude (23.6%), GPT4o-mini (47.5%) |
| 優位な制約に従った割合：Qwen-7B 14.4 / 54.0 / 57.3 / 65.8 | 同上 | Table 4、p. 7 | 14.4, 54.0, 57.3, 65.8 |
| Claude 3.5 Sonnet 23.6 / 32.4 / 36.8 / 62.0 | 同上 | Table 4、p. 7 | 23.6, 32.4, 36.8, 62.0 |
| GPT-4o mini 47.5 / 70.0 / 73.2 / 77.8 | 同上 | Table 4、p. 7 | 47.5, 70.0, 73.2, 77.8 |
| 順序を入れ替えた差は多くの組で小さく、Claude の多数派の条件で 85.8 % と 38.2 %（Consensus-1 と Consensus-2） | 同上 | 付録 Minimal Sensitivity to Ordering Effects、Table 8、p. 11–12 | Claude Consensus-1 85.8, Consensus-2 38.2; stronger recency bias |
| 順序を入れ替えた PAR の差は 0.2〜47.6 ポイント | https://arxiv.org/abs/2502.15851 | Table 8、p. 12 | Qwen 54.2/53.9, 53.6/61.0, 64.1/67.5; Claude 41.4/23.3, 43.6/30.0, 85.8/38.2; GPT4o-mini 72.2/67.7, 73.1/73.3, 88.0/67.7 |
| 二つの指示が矛盾すると Claude はどちらかを任意に選ぶことがある | https://code.claude.com/docs/en/memory | Write effective instructions | Claude may pick one arbitrarily |

## 連結の定式化

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| Mei ら：C = A(c_1, …, c_n) | https://arxiv.org/abs/2507.13334 | §3.1、式 (2)、p. 8 | C = A(c1, c2, . . . , cn) |
| A = Concat ∘ (Format_1, …, Format_n) | 同上 | §3.1、p. 9 | A = Concat ◦(Format1, . . . , Formatn) |
| F* の式と \|C\| ≤ L_max | 同上 | §3.1、式 (3)、p. 9 | Given a distribution of tasks T; F* = arg max_F E_{τ∼T}[Reward(P_θ(Y\|C_F(τ)), Y*_τ)], \|C\| ≤ L_max |
| τ は課題の分布 T から取った課題、Y*_τ は理想の出力、L_max はコンテクストの長さの上限 | https://arxiv.org/abs/2507.13334 | §3.1、p. 9 | τ is a specific task instance; Y*_τ is the ground-truth or ideal output; context length limit L_max |
| 部品は指示、外部の知識、ツールの定義、メモリー、状態、依頼の 6 種類 | 同上 | §3.1、p. 9 | c_instr, c_know, c_tools, c_mem, c_state, c_query |
| A の各関数はアテンションの癖のようなモデルの偏りに合わせて最適化する | 同上 | §3.1、p. 9 | optimized for the LLM’s architectural biases (e.g., attention patterns) |
| Liu ら は連結を「+」で書いた | https://arxiv.org/abs/2308.12097 | Figure 1、p. 1 | the ‘+’ symbol signifies the concatenation operation |
| 連結するのは指示、入力、応答 | https://arxiv.org/abs/2308.12097 | Figure 1、p. 1 | Instruction + Input sentence + Response / Input sentence + Instruction + Response |
