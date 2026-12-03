# ジャーゴンと禁止語句の検出：出典の記録

docs/society/survey/lexical-check.md に書いた数値と主張の出典である。位置の列の p. は、PDF のページ番号である。Web ページとファイルは、見出しかキーの名前で位置を示す。

## 語のなじみの近似

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| BCCWJ の語彙表には短単位と長単位の表がある | https://clrd.ninjal.ac.jp/bccwj/freq-list.html | 語彙表の一覧 | 短単位語彙表データ／長単位語彙表データ |
| BCCWJ は『現代日本語書き言葉均衡コーパス』 | https://clrd.ninjal.ac.jp/bccwj/freq-list.html | 冒頭 | 『現代日本語書き言葉均衡コーパス　第1部』（BCCWJ1） |
| 図書館書籍、出版書籍、雑誌、新聞、Yahoo!知恵袋、Yahoo!ブログのサンプルごとに頻度を対照できる | 同上 | BCCWJ主要コーパス語彙表 | 「図書館書籍」「出版書籍」「雑誌」「新聞」の固定長サンプルと、「Yahoo!知恵袋」「Yahoo!ブログ」の可変長サンプル |
| 日本語教育語彙表は日本語教師が作った難易度の表 | https://aclanthology.org/2020.lrec-1.381/ | §3、p. 2 | The Japanese Educational Vocabulary List (JEV) is a high-quality word complexity lexicon constructed by Japanese language teachers. |
| 日本語教育語彙表は 17,920 語、6 段階 | 同上 | §2.1、p. 2、Table 1、p. 3 | JEV has almost 18k words with 6 levels; Total 17,920 |
| 『日本語の語彙特性』の親密度は 18 歳以上 30 歳未満の 40 人の評定の平均 | https://repository.ninjal.ac.jp/record/3030/files/jnlp_27_133.pdf | p. 3 | 18 歳以上30 歳未満の40 人に対してアンケート調査により収集／公開評定データは40 人の評定値の平均値 |
| 『日本語の語彙特性』は約 8 万語 | 同上 | §1、p. 2 | 『新明解国語辞典第四版』の見出し項目約80,000 語 |
| 浅原の親密度は分類語彙表の 96,557 項目、1 項目に 16 人以上、評定者は全体で 3,392 人（異なり） | 同上 | 要旨、p. 1 | 96,557 項目／1 項目あたり最低16 人（異なり3,392 人） |
| 単語親密度は語をどのくらい知っているか、使うかの人の評価 | https://repository.ninjal.ac.jp/record/3030/files/jnlp_27_133.pdf | §1、p. 1–2 | 単語親密度は，人々がどのくらいその単語を知っているのか・使うのかといった，人の主観的な評価に基づく指標である |
| クラウドソーシングで集め、ベイズ線形混合モデルで推定した | 同上 | 要旨、p. 1 | 研究協力者の評定情報から単語親密度をベイジアン線形混合モデルにより推定した |
| 二つの親密度の順位相関は 41,634 対で、「知っている」の評定について 0.861 | 同上 | §4.5、表14、p. 14 | 表記と読みが同じ語彙項目が41,634 対／知っている 0.861 |
| SemEval 2016：Simple Wikipedia の頻度のしきい値、適合率 0.289、再現率 0.453、F 0.353 | https://aclanthology.org/S16-1085/ | Table 4、p. 8 | PLUJAGH SEWDFF: Precision 0.289, Recall 0.453, F-score 0.353 |
| SemEval 2016 の CWI は英語の非母語話者が語を理解できるかの 2 値の判定 | https://aclanthology.org/S16-1085/ | §2、p. 2 | predict whether or not a non-native English speaker would be able to understand the meaning of the target word |
| この方法が F で 1 位 | 同上 | §9、p. 9 | The PLUJAGH-SEWDFF system, which obtained the highest F-score |
| しきい値は Simple Wikipedia の頻度に対して学習した | 同上 | §9、p. 9 | learn thresholds over raw word frequencies from Simple Wikipedia |
| 言語モデルの確率のしきい値のベースラインは F 0.148 で、生の頻度を下回った | https://aclanthology.org/S16-1085/ | Table 4、p. 8、§9、p. 9 | (TB) Simple Wiki: F-score 0.148; consistently outperformed the “(TB) Simple Wiki” baseline, which uses language model probabilities |
| 主催者は、語の難しさを予測する最良の手掛かりは頻度だとまとめた | 同上 | 要旨、p. 1 | word frequencies remain the most reliable predictor of word complexity |
| CWI 2018 英語ニュース：頻度と長さのベースライン 0.7579、最良 0.8736 | https://aclanthology.org/W18-0507/ | §4.1、p. 4、Table 6、p. 5 | only frequency and length features; News: Camb 0.8736, Baseline 0.7579 |
| CWI 2018 の 2 値の課題の評価は正解率と macro F1 | https://aclanthology.org/W18-0507/ | §4.1、p. 4 | For the binary classification task, we have used the accuracy and macro-averaged F1 evaluation metrics. |
| 0.7579 と 0.8736 は F-1 の列の値 | https://aclanthology.org/W18-0507/ | Table 6、p. 5 | News F-1 Rank: Camb 0.8736 1 ... Baseline 0.7579 |
| LCP 2021：Web1T の対数頻度、単語 0.5287、複数語 0.6571 | https://aclanthology.org/2021.semeval-1.1/ | Table 3、p. 6 | Frequency Baseline 0.5287 (Task 1) / 0.6571 (Task 2); log-frequency from the Google Web1T |
| LCP 2021：最良は単語 0.7886、複数語 0.8612 | 同上 | Table 3、p. 6 | 0.7886 (1) / 0.8612 (1) |
| LCP 2021 のデータは英語、表の値は Pearson の相関 | https://aclanthology.org/2021.semeval-1.1/ | 要旨、p. 1、Table 3、p. 6 | is an English multi-domain corpus; The top 10 systems for each task according to Pearson’s correlation |
| LCP は語の難しさを連続値で予測する課題 | https://aclanthology.org/2023.bea-1.40/ | 要旨、p. 1 | Lexical complexity prediction (LCP) is the task of predicting the complexity of words in a text on a continuous scale. |
| MLSP は Multilingual Lexical Simplification Pipeline | https://aclanthology.org/2024.bea-1.51/ | §1、p. 2 | the Multilingual Lexical Simplification Pipeline (MLSP) shared task |
| MLSP は 10 言語で LCP と語の言い換え（LS）を扱う共有タスク | https://aclanthology.org/2024.bea-1.51/ | §1、p. 2 | provides a newly annotated dataset across 10 languages for LCP and LS |
| MLSP 2024 の日本語の評定者は非母語話者 | https://aclanthology.org/2024.bea-1.51/ | §4.1.6、p. 4 | We recruited 10 non-native annotators for LCP annotation |
| MLSP 2024 日本語：TUBELEX-JA の対数頻度 0.6420、TMU-HIT 0.7333 | 同上 | §4.3、p. 5、日本語の表、p. 15 | Pearson’s: Baseline Japanese 0.6420; TMU-HIT Japanese 2 0.7333 |
| 日本語の表で 0.7333 が最高値 | https://aclanthology.org/2024.bea-1.51/ | 日本語の表、p. 15 | Pearson’s: TMU-HIT 0.7333, TMU-HIT 0.6448, Baseline 0.6420, Archaeology 0.4851, RETUYT-INCO 0.4054, Archaeology 0.2803, GMU 0.1775, GMU 0.0350, SCaLAR −0.0660 |
| TMU-HIT の 2 番目の実行は GPT-4 の 3-shot | https://aclanthology.org/2024.bea-1.52/ | Table 2、p. 3 | Three-shot (Run 2) |
| 頻度のベースラインは英語とシンハラ語を除く全言語で 2〜4 位 | https://aclanthology.org/2024.bea-1.51/ | §6、p. 8 | ranking between the 2nd and 4th system for all languages except for English and Sinhala |
| 日本語教育語彙表の 3 段階：語の頻度 0.646、4 種の素性 0.763 | https://aclanthology.org/2020.lrec-1.381/ | Table 2、p. 3 | Comparison: word frequency (WF) 0.646; Ours: POS+CF+WF+WE 0.763 |
| 評価は正解率、4 種の素性は品詞、文字の頻度、語の頻度、語の埋め込み | https://aclanthology.org/2020.lrec-1.381/ | §3.1、p. 2、Table 2、p. 3 | four types of features: part of speech, character frequency, word frequency, and word embedding; Table 2: Accuracy for word complexity estimation. |
| 表 2 で 0.763 が最高値 | https://aclanthology.org/2020.lrec-1.381/ | Table 2、p. 3 | 0.487, 0.516, 0.549, 0.646, 0.703, 0.763, 0.757, 0.735, 0.716, 0.671 |
| Ide ら：α は CK 群 0.32、非 CK 群 0.31、合わせると 0.19 | https://aclanthology.org/2023.bea-1.40/ | §4、p. 3 | The IAA is 0.32 in the CK group, and 0.31 in the non-CK group, while it would be 0.19 if we merged the groups. |
| α は Krippendorff の α | https://aclanthology.org/2023.bea-1.40/ | §4、p. 3 | using Krippendorf’s α for interval values |
| Ide らのデータは日本語の語の難しさ | https://aclanthology.org/2023.bea-1.40/ | 標題、p. 1 | Japanese Lexical Complexity for Non-Native Readers: A New Dataset |
| CK 群は中国語か韓国語を母語とする評定者 | 同上 | 要旨、p. 1 | separate complexity scores for Chinese/Korean annotators and others |
| Guo ら：計算機科学の研究者 11 名 | https://aclanthology.org/2024.naacl-long.255/ | 要旨、p. 1 | term familiarity annotations from 11 computer science researchers |
| 22 分野の要旨 100 本 | 同上 | §4.1、p. 3 | 100 abstracts covering the 22 domains |
| 956 語、計 10,571 件 | 同上 | §4.2、p. 4 | a total of 10,571 familiarity ratings for 956 terms |
| 15 % の語で評定者の半数が分かれた | 同上 | §4.4、p. 5 | For 15% of the terms, half the annotators disagreed |
| 予測の対象はなじみのない語 | 同上 | §3.2、p. 3 | our goal is to predict the subset of terms unfamiliar to R |
| 多数決 71.5 / 69.6 / 73.4、似た 1 名 71.9 / 76.0 / 68.2 | 同上 | Table 2、p. 6 | Oracle Majority 71.5 69.6 73.4; Nearest-neighbor 71.9 76.0 68.2 |
| Lasso（本人）60.6 / 55.3 / 67.2 | 同上 | Table 2、p. 6 | Individual 60.6 55.3 67.2 |
| GPT-4 63.1 / 100.0 / 46.1、本人の論文を渡すと 64.2 / 98.7 / 47.6 | 同上 | Table 2、p. 6 | GPT Baseline 63.1 100.0 46.1; Context-enhanced 64.2 98.7 47.6 |
| GPT-4 の Baseline は語と要旨を渡す | https://aclanthology.org/2024.naacl-long.255/ | §5.2、p. 6 | Baseline: providing only the term and abstract containing the term |
| Table 2 の列は F1、Recall、Precision | https://aclanthology.org/2024.naacl-long.255/ | Table 2、p. 6 | Model F1 Recall Precision |
| GPT-4 はなじみのない語を出し過ぎ、誤りの多くは大半がなじみありとした語 | 同上 | §6 RQ4、p. 8 | the GPT method over-predicts unfamiliarity: incorrect predictions are usually for terms that most annotators were familiar with |
| Enomoto ら：GPT-4 の難しさはほぼ 0.0〜0.1 に分布した | https://aclanthology.org/2024.bea-1.52/ | §2.2、p. 2 | the complexities generated by Pbase distributed nearly 0.0 to 0.1 |
| 著者らは GPT-4 にはほぼ全ての語が易しいと述べた | https://aclanthology.org/2024.bea-1.52/ | §2.2、p. 2 | which means that almost all words are easy to understand for GPT-4 |
| 分布は人の評定の分布と違った | 同上 | §2.2、p. 2 | this distribution differed from that of the gold complexities |
| 理解度を 4 段階に分けた | https://www2.ninjal.ac.jp/gairaigo/Teian1/iikae_teian1.pdf | 資料の利用に関する留意事項、p. 6 | 理解度は，大きく４段階に分けて示す |
| 最上位は 4 人に 3 人を超える段階 | https://www2.ninjal.ac.jp/gairaigo/Teian1/iikae_teian1.pdf | p. 6 | ★★★★  その語を理解する人が国民の４人に３人を超える段階 |
| ★☆☆☆〜★★★☆の語を分かりにくい外来語とした | 同上 | p. 7 | ★☆☆☆から★★★☆までの語を，本提案では「分かりにくい外来語」として扱います |
| 4 人に 3 人を超える段階を定着とした | 同上 | p. 6–7 | ★★★★の語は，すでに十分に定着しており |
| 60 歳以上の理解度を別に示し、「インパクト」「ケア」も含めた | 同上 | p. 7 | 「インパクト」「ケア」「デイサービス」など，国民全体では★★★★である語でも，あえて本提案に含めた |
| 60 歳以上の理解度を別に示した | https://www2.ninjal.ac.jp/gairaigo/Teian1/iikae_teian1.pdf | p. 7 | 「６０歳以上」の情報を特に取り上げて示しています |
| 最上位の語を含めたのは、この年齢層への配慮から | https://www2.ninjal.ac.jp/gairaigo/Teian1/iikae_teian1.pdf | p. 7 | あえて本提案に含めたものがあるのは，この点への配慮が現段階では必要だと考えるからです |

## 一般語が分野の語になる場合と翻訳調

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| NPMI の式 | https://arxiv.org/abs/2212.09676 | 式 (1)、p. 3 | Tf(t) = log(P(t∣f)/P(t)) / −log P(t, f) |
| NPMI は正規化した自己相互情報量 | https://arxiv.org/abs/2212.09676 | §3、p. 3 | normalized pointwise mutual information (NPMI) |
| 背景のコーパスは要旨 1,200 万件と Wikipedia の段落 | 同上 | §2.1、p. 2、§3.1、p. 3 | 12.0 million abstracts; the combined background dataset of CONTEMPORARY S2ORC and WIKISAMPLE |
| ScholarBERT の言い換えの候補で語義に分けた | 同上 | §3.2.1、p. 4 | use ScholarBERT to predict each instance’s top s = 5 substitutes |
| 語義に分けたのは広く使われる語 | https://arxiv.org/abs/2212.09676 | §3.2.1、p. 4 | a case-insensitive target vocabulary of 6,497 “widely used” words |
| 語義ごとに同じ式で $S_f(t_i)$ を求めた | 同上 | 式 (2)、p. 4 | Sense NPMI uses the same formula as type NPMI |
| kernel は Operating system で 0.321、network は Computer network で 0.327 | 同上 | Table 2、p. 6 | kernel / Operating system / 0.321; network / Computer network / 0.327 |
| 11,548 の組で、再現率の AUC は語義 0.0675、語 0.0434 | 同上 | §4.1、p. 5、Figure 3 | 11,548 vocabulary word and subfield pairs; Sf(t), dynamic γ 0.0675; Tf(t) baseline 0.0434 |
| 組は Wiktionary で分野の用法の印が付いた語義から作った | https://arxiv.org/abs/2212.09676 | §4.1、p. 5 | We map Wiktionary labels in English definitions of target words using exact string matching to fields and subfields. |
| Wiktionary の網羅性を前提にできないので、適合率を計算から外した | 同上 | §4.1、p. 5 | We do not calculate precision, because Wiktionary is not necessarily comprehensive for all subfields. |
| 同じコーパスでほぼ 100 %、別の原語からの翻訳では 60 % を下回ることもある | https://aclanthology.org/Q15-1030/ | §2、p. 2–3 | accuracy is near 100%; but when evaluated on translations from a different language, accuracy drops significantly, in some cases below 60% |
| 別の分野でも正解率が下がる | 同上 | §2、p. 2 | When these classifiers are tested on texts from different domains, or in a different genre, or translated from a different language, classification accuracy dramatically deteriorates. |
| Sakaguchi ら：日本語で書かれた文と英語からの機械翻訳を見分ける | https://aclanthology.org/2024.lrec-main.755/ | 要旨、p. 1 | we train a neural classifier to distinguish native language from machine translation |
| 分類は文ごと | https://aclanthology.org/2024.lrec-main.755/ | §3.1、p. 3 | a sentence-level neural classifier |
| 正解率は BoW 0.88（88 %）、RoBERTa に BoW を加えたモデル 0.95（95 %） | 同上 | Table 2、p. 5 | BoW 0.88; RoBERTa (+BoW) 0.95 |
| 予測に効いた表現を取り出し、人手で確かめた | 同上 | 要旨、p. 1 | Our manual evaluation revealed that our method successfully identified characteristic expressions of the native language |
| termextract の手法：単名詞に連接する名詞の頻度で複合名詞にスコアを付ける | https://forest.ynu.ac.jp/Forest/TermExtraction/NL.pdf | 要旨、p. 1 | ある単名詞が複合名詞を形成するために連接する名詞の頻度を用いる |
| NTCIR-1 TMREC は情報処理の抄録 1,870 件、正解の用語 8,834 語 | 同上 | §4.1、p. 4 | 1,870 の抄録からなる／正解用語は8,834 語 |
| 上位 1,400 候補まで FLR が最も良い（値は図） | 同上 | §4.2、p. 5、図4 | 1,400 語まではFLR が最も優れた結果を示し |
| 比べたのは LR、FLR、MC-value の三つ | https://forest.ynu.ac.jp/Forest/TermExtraction/NL.pdf | §4.2、p. 4 | 1) 連接頻度LN(N), RN(N) を用いたLR、2) LR に候補語の独立出現数を考慮したFLR、3) MC-value |
| FLR は連接の頻度のスコア LR に候補の出現頻度を掛けたスコア | https://forest.ynu.ac.jp/Forest/TermExtraction/NL.pdf | §3、p. 4 | FLR(CN) = f(CN) × LR(CN) |
| スコアは用語としての適切さを表す | 同上 | §2、p. 2 | 用語候補に用語としての適切さを表すスコア付け |
| 三つのスコアは読み手のなじみとは別の量（推論。訳文は「出典から導くと」と書く） | https://forest.ynu.ac.jp/Forest/TermExtraction/NL.pdf | §3、p. 2–4 | スコアの材料は、コーパスでの連接の頻度と出現頻度だけである（FLR(CN) = f(CN) × LR(CN)）。読み手の評定は使わない。ここから導いた |

## 言語モデルの値と共起の強さ

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| 相互情報量の式 | https://aclanthology.org/J90-1003/ | p. 2 | I(x, y) = log2 P(x, y) / (P(x) P(y)) |
| perplexity の式 | https://aclanthology.org/2021.acl-long.405/ | §3.3、式 (1)、p. 4 | PPL = ∏ p(wi∣w<i)^(−1/N) |
| surprisal の式 | 同上 | §3.3、式 (2)、p. 4 | I(sk) = −log p(wl, · · · , wm∣w<l) |
| $P(x, y)$ は $w$ 語以内の出現の回数から求める | 同上 | p. 2 | counting the number of times that x is followed by y in a window of w words |
| $w = 5$ | 同上 | p. 3 | the window size, w, will be set to five words as a compromise |
| 窓が狭いと定型の言い回し、広いと意味の関係 | 同上 | p. 2 | Smaller window sizes will identify fixed expressions ... larger window sizes will highlight semantic concepts |
| 回数 5 以下の対は不安定なので除く | 同上 | p. 3 | we will not discuss word pairs with f(x,y) ≤ 5 |
| 局所的な典型性の定義（ε はしきい値、差の絶対値を $d_t$ と書いた） | https://arxiv.org/abs/2202.00666 | Definition 3.5、p. 6 | ∣log p(yt ∣ y<t) + H(Yt ∣ Y<t = y<t)∣ < ε |
| 人の文の差の分布は 0 の付近に集まる | 同上 | §4.2、p. 7、Figure 1 | the centering of these distributions around ≈0 suggests that this value is H(Yt ∣ Y<t = y<t) |
| モデルの復号で作った文は情報量が低い | 同上 | §4.2、p. 7 | produce strings with much higher probability, i.e., with lower information content |
| GLTR の AUC：BoW 0.63、確率の平均 0.71、順位の分布 0.87 | https://aclanthology.org/P19-3019/ | Table 1、p. 4 | Bag of Words 0.63; (Test 1 - GPT-2) Average Probability 0.71; (Test 2 - GPT-2) Top-K Buckets 0.87 |
| 判別はロジスティック回帰 | https://aclanthology.org/P19-3019/ | Table 1、p. 4 | Distributional information yield a higher informativeness than word-features in a logistic regression. |
| 人の文は上位 100 位の外の語を 2.41 倍多く使う | 同上 | §4、p. 4 | Real texts use words outside of the top 100 predictions 2.41 times as frequently under GPT-2 |
| LLM が書いたジャーゴンは言語モデルから見て予測しやすい語として現れる（仮説） | https://aclanthology.org/P19-3019/ と https://arxiv.org/abs/2202.00666 | §4、p. 4 と §4.2、p. 7 | 生成文は上位 100 位の外の語が少なく、復号で作った文は情報量が低い。この二つから導いた仮説である |
| Binoculars は偽陽性率 0.01 % で 90 % 以上を検出 | https://arxiv.org/abs/2401.12070 | 要旨、p. 1 | Binoculars detects over 90% of generated samples from ChatGPT (and other LLMs) at a false positive rate of 0.01% |
| Binoculars は Falcon-7B と Falcon-7B-Instruct を使う | 同上 | §3、p. 4 | Falcon-7B and Falcon-7B-Instruct respectively |
| 二つの近いモデルを対比した値で判定する | https://arxiv.org/abs/2401.12070 | 要旨、p. 1 | a score based on contrasting two closely related language models |

## 一覧と品詞のパターンによる検出

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| SECC の評価データは技術文書から取った 253 文 | https://aclanthology.org/1995.tmi-1.10/ | §2、p. 5 | this test suite contains 253 sentences |
| 例文は技術文書の書き手の文書から取った | 同上 | §2、p. 5 | All the examples are taken from text material produced by the technical writers |
| 手で付けた誤り 541 件、適合率 87 %、再現率 93 % | 同上 | §2、p. 5 | SECC’s precision rate for our test suite is then 501/574, i.e. 87%; its recall rate is 501/541, i.e. 93%. |
| 直した後は 93 % と 94 % | 同上 | §2、p. 6 | a precision rate of 93% and a recall rate of 94% |
| 冠詞の規則は 32 % と 75 % | 同上 | §2、p. 8 | scores only 32% for precision (75% for recall) |
| 冠詞の規則は辞書での名詞の可算と不可算の記述に頼る | 同上 | §2、p. 8 | This rule relies heavily on exhaustive and correct coding of the mass-count distinction in the monolingual lexicon. |
| BSEC は 79 % と 89 %、実文書の標本、頻度の高い 10 規則 | 同上 | §2、p. 5、脚注 14 | a precision rate of 79% and a recall rate of 89%; BSEC only tested for the 10 most frequently occurring rules |
| BSEC は Boeing のチェッカーで、評価は Wojcik ら | https://aclanthology.org/1995.tmi-1.10/ | §2、p. 5 | Wojcik et al. (the Boeing BSEC) |
| 誤検出 73 件のうち 29 件はすぐ直せた | 同上 | §2、p. 5–6 | of which 73 were spurious; 29 (6+18+5) spurious errors could be eliminated right away |
| 29 件は規則と辞書の不備 | 同上 | §2、p. 6 | all cases of lingware problems, monolingual lexicon problems and “bilingual” lexicon problems were easy to solve |
| SECC と BSEC のどちらでも、最多の違反は Simplified English にない語の使用 | 同上 | 脚注 18、p. 7 | Four of these phenomena are also in the BSEC top-10 of most frequent errors: usage of non-SE words (1st) ... For both applications, errors against SE word usage are by far the most frequent. |
| SECC が自動で直した 238 文で収束率 77 %（そのまま残った文の割合） | 同上 | §3.2、p. 13 | the convergence rate is (238-55)/238 = 183/238, i.e. 77% |
| 収束率は自動で直した文のうち、2 回目に変わらない文の割合 | 同上 | §3、p. 10 | Convergence = number of automatically corrected sentences (run1) that remain untouched (run2) |
| 「そのまま」は、新しい修正も元の指摘の消失も起きないこと | 同上 | §3、p. 10 | The notion “untouched” goes in two directions |
| 規則の不具合 17 件を直すと 84 % | 同上 | §3.2、p. 13 | All 17 cases of lingware problems could indeed be fixed; from 77% to 84% |
| 機能表現と同じ形態素列が内容的な用法でも現れ、用法の判定が要る | https://www.anlp.jp/proceedings/annual_meeting/2005/pdf_dir/C3-1.pdf | §1、p. 1 | 機能表現を正しく検出するには，単に機能表現と同一の形態素列を検出するだけでなく，その形態素列の用法を判定しなければならない |
| JUMAN は形態素解析器、KNP は構文解析器 | https://www.anlp.jp/proceedings/annual_meeting/2005/pdf_dir/C3-1.pdf | §1、p. 1 | 形態素解析器JUMAN1) と構文解析器KNP2) の組合わせ |
| 52 表現の 2,600 例文 | https://www.anlp.jp/proceedings/annual_meeting/2006/pdf_dir/A4-5.pdf | §4.1、p. 3 | 52 表現に対する2600 例文(1 つの表現につき50 例文) |
| 機能表現の例「にあって」「というものの」 | https://www.anlp.jp/proceedings/annual_meeting/2006/pdf_dir/A4-5.pdf | §3、p. 3 | 文（1）は「にあって」を、文（2）は「というものの」をそれぞれ用いて |
| 土屋らの規則は形態素の情報を使う | https://www.anlp.jp/proceedings/annual_meeting/2005/pdf_dir/C3-1.pdf | 標題、p. 1 | 形態素情報を用いた日本語機能表現の検出 |
| SVM の検出器は形態素の素性とチャンクの素性を使う | https://www.anlp.jp/proceedings/annual_meeting/2006/pdf_dir/A4-5.pdf | §4.3、p. 3 | 「MF+CF」は、形態素素性とチャンク素性を用いた場合／SVM を用いたチャンキング手法 |
| 表3 の列は精度、再現率、F 値 | 同上 | 表3、p. 4 | 精度 再現率 F 値 判別率 |
| 表3 の値は % | https://www.anlp.jp/proceedings/annual_meeting/2006/pdf_dir/A4-5.pdf | 表3、p. 4 | 各検出器の検出性能(%) |
| 機能表現は複数の語で関係を表す表現 | https://www.anlp.jp/proceedings/annual_meeting/2005/pdf_dir/C3-1.pdf | §1、p. 1 | 複数の語が定型的・複合的に使われ，ひとかたまりの表現として機能的な関係を表す表現が多数存在する．このような表現は機能表現と呼ばれ |
| 人手の規則（土屋ら）86.8 / 83.7 / 85.2 | 同上 | 表3、p. 4 | 人手により作成した規則 86.8 83.7 85.2 |
| SVM（MF+CF）87.6 / 91.1 / 89.3 | 同上 | 表3、p. 4 | MF+CF 87.6 91.1 89.3 |
| JUMAN/KNP 89.2 / 49.3 / 63.5、用法を区別しない評価 | 同上 | 表3、p. 4、§4.3、p. 3 | JUMAN/KNP 89.2 49.3 63.5／機能表現の用法の区別を意識した検出は行わないため、ラベルF、A、M を正解とする評価のみを行った |
| prh は expected と pattern で書く | https://github.com/prh/prh/blob/master/misc/prh.yml | rules | expected: デフォルト / pattern: ディフォルト |
| pattern には正規表現も書ける | https://github.com/prh/prh/blob/master/misc/prh.yml | rules | patternには正規表現が利用可能 |
| specs の結果が合わないと読み込みに失敗する | 同上 | rules の jQuery の例 | 変換結果が期待通りではなかった場合、ルールのロードに失敗する |
| 否定の後読みで除外を書ける | 同上 | rules のソフトウェアの例 | pattern: /(?<!日経)ソフトウエア/ |
| 取り込んだ規則は ignoreRules で外せる | 同上 | imports | importするルールで不都合なものは殺すことができる |
| WEB+DB_PRESS.yml の規則は 1,296、specs 付きは 37 | https://github.com/prh/rules/blob/master/media/WEB+DB_PRESS.yml | ファイル全体 | `expected:` の行 1,296、`specs:` の行 37（2026-11-16 に取得したファイルを grep で数えた） |
| LanguageTool は計算で判定できる規則を選ぶ | https://dev.languagetool.org/developing-robust-rules | Development model | Be sure the rule you choose is computable. |
| 出現が極端に少ない規則は避ける | 同上 | Development model | Try to avoid rules with extremely low incidence. |
| Wikipedia で規則を試し誤検出を探す | 同上 | The Rule Editor | its main use is to find false alarms that your rule would trigger |
| Tatoeba の文も使う | 同上 | Local Wikipedia Checks | you would specify the downloadable file from Tatoeba |
| 警告すべき文と警告すべきでない文のファイル | 同上 | Create example files | create a “should warn” file and a “should not warn” file |
| 変更の前後の差分を取る | 同上 | Local Plain Text Checks | It will print a diff of the old versus the new results. |
| 「外来語」言い換え提案は行政白書と新聞から候補を取った | https://www2.ninjal.ac.jp/gairaigo/Teian1/iikae_teian1.pdf | p. 4 | 国の省庁の行政白書や新聞など公共性の高いものを対象として |
| 全国調査で定着度を調べた | 同上 | p. 4 | 定着度を知るための全国的な調査を実施 |

## ルールベースのチェックと LLM の分担

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| Java の 380 ファイル | https://arxiv.org/abs/2510.23068 | 要旨、p. 1 | Checkstyle+ is evaluated on a sample of 380 Java code files |
| 380 ファイルでコメント 2 項目と命名 7 項目を調べた | https://arxiv.org/abs/2510.23068 | §IV.D、p. 6 | executed on the same 380 code samples, focusing on 2 documentation guidelines (1.1.1 and 1.1.2), and 7 naming guidelines |
| 9 項目は意味の理解が要る項目 | 同上 | §III.A、p. 3 | their enforcement often depends on additional understanding of the structure, intent, and meaning of identifiers or documentation |
| 対象は Google Java Style Guide の項目 | https://arxiv.org/abs/2510.23068 | §III.A、p. 3 | code style guidelines from the Google Java style guide [13] |
| 9 項目を Gemini 2.5 Pro に任せ、ほかは Checkstyle | 同上 | §III.A–B、p. 3–4 | All other remaining guidelines are handled by the default Checkstyle checks; Checkstyle+ uses gemini-2.5-pro as its default model |
| プロンプトは違反ごとに項目の番号と行番号を書かせる | https://arxiv.org/abs/2510.23068 | §III.B、p. 4 | Each violation in the response was required to include both the relevant guideline section number and the corresponding line number |
| 正解は Checkstyle の候補を人が確かめ、見逃しを書き足した | 同上 | §IV.B、p. 5 | These outputs were then manually reviewed by a human evaluator to eliminate false positives and to annotate cases where Checkstyle failed to detect violations. |
| 論文の表 II の見出しは命名の 6 項目で、本文の 9 項目と食い違う | 同上 | Table II、p. 8 | Quantitative comparison of Checkstyle and Checkstyle+ across six naming-related guidelines. |
| Table II の列名 | https://arxiv.org/abs/2510.23068 | Table II、p. 8 | Tool, Total Issues, True Pos., False Pos., False Neg., Precision, Recall, F-Measure |
| Checkstyle：1,052 / 2 / 384、0.99 / 0.73 | 同上 | Table II、p. 8 | Checkstyle 1436 1052 2 384 0.99 0.73 0.84 |
| Checkstyle+：1,434 / 1 / 2、0.99 / 0.99 | 同上 | Table II、p. 8 | Checkstyle+ 1436 1434 1 2 0.99 0.99 0.99 |
| 1 ファイルの時間 0.89 秒と 47.15 秒 | 同上 | §V.B、p. 7 | Checkstyle maintained an average processing time of only 0.89 seconds per file, Checkstyle+ averaged 47.15 seconds |
| 47.15 秒は LLM の推論の時間を含む | https://arxiv.org/abs/2510.23068 | §V.B、p. 7 | Checkstyle+ averaged 47.15 seconds due to the additional time required for LLM inference |
| 同じ 10 ファイルを 10 回実行し、出力どうしの文字列の類似度を測った | 同上 | §IV.E、p. 6 | running Checkstyle+ ten times on the same set of 10 Java code files; Pairwise textual similarity between outputs was computed |
| LLM は頼まれていない推奨を足し、誤検出になる | 同上 | §IV.E、p. 6 | it tends to give additional recommendations that were not eplicitly asked, creating false positives |
| 一致度は違反に限ると 92.31 %、警告を含めると 55.33 % | 同上 | §V.C、p. 8 | Including warnings resulted in lower stability (55.33%) ... produced much higher score of 92.31% |
| 警告は項目に書かれていない文体と読みやすさの指摘 | https://arxiv.org/abs/2510.23068 | §III.B、p. 4 | stylistic or readability issues not explicitly stated in the guidelines were labeled as warnings |
| 前の文を連結すると再現率が上がり適合率が下がる | https://aclanthology.org/2021.bea-1.8/ | §3.4、p. 4 | recall improves at the cost of precision |
| 文書単位のモデルの上げ幅の最大値は 3.64、3.37、1.84 | 同上 | §3.4、p. 4 | improves the Baseline by up to 3.64 F0.5 on BEA-dev, 3.37 on CoNLL-2014, but just 1.84 on FCE-test |
| F0.5 の上がり幅は主語と動詞の一致 +10.40、前置詞 +10.00、名詞の数 +8.65、限定詞 +8.57、代名詞 +8.32 | 同上 | 付録 C、p. 9 | The largest improvements in F0.5 over the sentence-level baseline are observed for VERB:SVA (+10.40), followed by PREP (+10.00), NOUN:NUM (+8.65), DET (+8.57), PRON (+8.32) |
| NOUN:NUM は名詞の単数と複数、DET は限定詞の誤りの種類 | https://aclanthology.org/2021.bea-1.8/ | §3.5、p. 5 | subject-verb agreement, preposition, noun number, determiner and pronoun errors |
| 一致、代名詞の指す先（coreference）、時制の誤りは、訂正で文の外の情報に頼る傾向が強い | 同上 | §3.5、p. 5 | correction of errors involving agreement, coreference or tense is more likely to rely on information outside the current sentence |
| 改善は話題に合わせた語の選択からも生じた | 同上 | §3.5、p. 5 | improvements also come from topic-aware lexical choice |
| 遠くの文脈の効果は小さい | 同上 | §3.4、p. 5 | long-distance context has limited impact on GEC |
| とても長い文脈は要らない | 同上 | §5、p. 5 | context is useful in GEC but very long context is not necessary for improved performance |

## 処理時間とメモリー

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| BCCWJ の 6 万文、10 分割の交差検定 | https://arxiv.org/abs/2406.17185 | §4.1、p. 5 | The corpus consists of 60k Japanese sentences; we conducted 10-fold cross-validation |
| CPU 1 スレッド | 同上 | §4.1、p. 5 | We conducted all experiments in a single thread |
| MeCab と IPADic 65.4 ms、UniDic 161.5 ms、sudachi.rs 169.5 ms | 同上 | Table 1、p. 6 | MeCab IPADic 65.4; UniDic 161.5; sudachi.rs 169.5 |
| 1 件の通信の待ち時間はミリ秒の単位に収まる（見積もり） | https://arxiv.org/abs/2406.17185 | Table 1、p. 6 | 6 万文の 10 分の 1（約 6,000 文）を 169.5 ms で解析するので、1 文当たり約 0.03 ms になる。この値から見積もった |
| PROBING はハッシュ表のデータ構造 | https://aclanthology.org/W11-2123/ | 要旨、p. 1 | The PROBING data structure uses linear probing hash tables |
| KenLM は 8 億 3,400 万トークンで学習した 5-gram | https://aclanthology.org/W11-2123/ | §5.2、p. 7 | a 5-gram English language model on 834 million tokens |
| 1 スレッドで 1 ms に 1,818 回と 1,139 回、5.28 GB と 2.72 GB | 同上 | Table 1、p. 8 | PROBING 1818 5.28; TRIE 1139 2.72 |
