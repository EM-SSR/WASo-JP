# 文章のまとまりと、ファイルとディレクトリーへの分け方：出典の記録

docs/society/survey/discourse-structure.md に書いた数値と主張の出典である。位置の列の p. は、雑誌や会議録のページ番号である。ページ番号のない資料は、節の名前で示す。出典が小数で書いた割合（正解率、適合率、再現率、F1）は、ドキュメントでは % に直して書いた。

## 結束性と一貫性

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| Morris & Hirst は、まとまりを結束性と一貫性に分けた | https://aclanthology.org/J91-1002/ | §1.3、p. 24–25 | There is a danger of lumping the two together and losing the distinct contributions of each to the understanding of the unity of text. |
| 結束性は文章の要素の間の関係で、指示、省略、代用、接続、語彙的結束性がある | 同上 | §1.3、p. 25 | cohesion relations are relations among elements in a text: reference, ellipsis, substitution, conjunction, and lexical cohesion. |
| 結束性は人が容易に見つけ、語彙的結束性は計算でも見つかる | 同上 | §1.3、p. 25 | We will show below that lexical cohesion is computationally feasible to identify. |
| 結束性は人が容易に見つける | 同上 | §1.3、p. 25 | the identification of ellipsis, reference, substitution, conjunction, and lexical cohesion is a straightforward task for people. |
| 一貫性は節や文の間の関係で、詳述、根拠、原因、例示などがある | 同上 | §1.3、p. 25 | A coherence relation is a relation among clauses or sentences, such as elaboration, support, cause, or exemplification. |
| どの一貫性の関係かを決めるのは、人にも難しい | 同上 | §1.3、p. 25 | the identification of a specific coherence relation from a given set is not a straightforward task, even for people. |
| Coh-Metrix は、結束性を文章の性質、一貫性を読み手の表象の性質と定義する | https://doi.org/10.3758/BF03195564 | p. 193 | cohesion is a characteristic of the text, whereas coherence is a characteristic of the reader's mental representation of the text content. |
| Coh-Metrix は 200 を超える指標を計算する | 同上 | 要旨、p. 193 | over 200 measures of cohesion, language, and readability |
| 文 $i$ と $j$ に共参照があれば $R_{ij}=1$ とする $n \times n$ の行列 | 同上 | p. 199 | The value of Rij is 1 if the two sentences have at least one co-referential relation; otherwise, it is 0. |
| 共参照は、名詞や代名詞が文章の中のほかの語句を指す関係 | 同上 | p. 198 | Co-reference occurs when a noun, pronoun, or NP refers to another constituent in the text. |
| local-1 は隣り合う文の組のうち名詞を共有する割合 | 同上 | 式 (3)、p. 199 | Σ_{i=1}^{n−1} R_{i,i+1} / (n − 1) |
| global は全ての文の組のうち共参照のある割合 | 同上 | 式 (4)、p. 200 | Σ R_ij (i < j) / (n × (n − 1)/2) |
| 距離 $d$ に $1/d$ の重みを付ける | 同上 | p. 199 | the corresponding weights are 1, 1/2, 1/3, ..., 1/k, respectively. |
| 今回読んだ資料で、距離で重みを付ける式は Coh-Metrix の $1/d$ | 同上 | p. 199 | 読んだ資料のうち、関係に距離の重みを付ける式を書いていたのは Coh-Metrix の Weighted distance between sentences である（log.md の検索の結果） |
| LSA は Latent Semantic Analysis | 同上 | p. 196 | Latent semantic analysis (LSA) is a statistical representation of word and text meaning |
| LSA の指標は、文のベクトルのコサインを使う | 同上 | p. 200 | The LSA local measure is the mean cosine value between adjacent pairs of sentences in the text. |

## 局所的な一貫性と、まとまりのない箇所の検出

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| 中心が続く遷移は continuation、移る遷移は shifting | https://aclanthology.org/J95-2003/ | §3、p. 209 | CENTER CONTINUATION / CENTER RETAINING / CENTER SHIFTING |
| 中心が続く遷移は、移る遷移より好まれる（Rule 2） | 同上 | §6 Rule 2、p. 215 | Sequences of continuation are preferred over sequences of retaining; and sequences of retaining are to be preferred over sequences of shifting. |
| 中心の移動は、それ自体では話の区切りを示さない | 同上 | 脚注 8、p. 210 | Shifting of the center does not in itself mark a discourse segment boundary. |
| 中心は発話が焦点を当てる対象 | 同上 | 要旨、p. 203 | This paper concerns relationships among focus of attention, choice of referring expression, and perceived coherence of utterances within a discourse segment. |
| entity grid は文を行、共参照でまとめた対象を列とする | https://aclanthology.org/J08-1001/ | §3.1、p. 6 | The rows of the grid correspond to sentences, and the columns correspond to discourse entities. |
| セルは S、O、X、– | 同上 | §3.1、p. 6 | subject (S), object (O), or neither (X). Entities absent from a sentence are signaled by gaps (–). |
| 文章を遷移の確率のベクトル $\Phi$ で表す | 同上 | §3.2、p. 7 | Φ(xij) = (p1(xij), p2(xij), ..., pm(xij)) |
| 遷移の確率は、遷移の数を長さ $k$ の遷移の総数で割る | 同上 | §3.2、p. 7 | computed as a ratio of its frequency [i.e., six] divided by the total number of transitions of length two [i.e., 75] |
| 遷移は、隣り合う文での対象の役割の並び | 同上 | §3.2、p. 7 | A local entity transition is a sequence {S, O, X, –}n that represents entity occurrences and their syntactic roles in n adjacent sentences. |
| 並べ替えの課題の正解率 Earthquakes 87.2 %、Accidents 90.4 % | 同上 | Table 5、p. 16 | Coreference+Syntax+Salience+: 87.2 / 90.4 |
| Earthquakes は地震の記事、Accidents は航空事故の報告 | 同上 | §4.2、p. 15 | The second includes narratives from the National Transportation Safety Board's aviation accident database (Accidents). |
| 偶然は 50 % | 同上 | §4.2、p. 15 | random prediction results in an accuracy of 50%. |
| GCDC は4分野、各 1,200 件、低・中・高 | https://aclanthology.org/W18-5023/ | §2.5、p. 216 | The resulting four domains each contain 1200 texts ... scored as {low, medium, high} coherence |
| GCDC は Grammarly Corpus of Discourse Coherence | 同上 | §2.5 | Grammarly Corpus of Discourse Coherence |
| 専門家どうしの重み付き κ は 0.181〜0.386 | 同上 | Table 4、p. 217 | expert: Yahoo 0.386, Clinton 0.250, Enron 0.273, Yelp 0.181 |
| 3段階の正解率は最良のモデルで 54.4〜61.0 % | 同上 | Table 5、p. 219 | Yahoo 54.9 (PARSEQ), Clinton 61.0 (CLIQUE), Enron 54.4 (CLIQUE), Yelp 54.4 (PARSEQ) |
| entity grid は 38.0〜46.0 % で、3分野で多数派の基準を下回った | 同上 | Table 5、p. 219 | EGRID 38.0 / 43.0 / 46.0 / 45.5; Majority class 41.0 / 55.5 / 44.0 / 54.0 |
| 多数派の基準は、常に件数の多い評価を答える方法 | 同上 | Table 5、p. 219 | Majority class |
| 低い文章の割合は 14.8〜30.0 % | 同上 | §4.4、p. 220 | Low coherence %: 30.0 / 16.6 / 18.4 / 14.8 |
| 低い文章を拾う $F_{0.5}$ は最良で 0.199〜0.481 | 同上 | Table 8、p. 220 | SENTAVG 0.481 (Yahoo), EGRAPH 0.382 (Clinton), SENTAVG 0.393 (Enron), SENTAVG 0.199 (Yelp) |
| $F_{0.5}$ は適合率を重く見る指標で、文章へのフィードバックの評価に使われる | 同上 | §4.4、p. 220 | precision is emphasized twice as much as recall. This is in line with evaluation standards in other writing feedback applications |
| Shen らの課題は、別の文章の1文を混ぜて当てる | https://aclanthology.org/2021.tacl-1.38/ | §2.1、p. 622 | intruder sentences are selected from a second document, and there is only ever a single intruder sentence per document. |
| Wikipedia の文書で、ALBERT-xxLarge の文の単位の F1 は Wikipedia で学習して 71.5 %、CNN で学習して 33.2 %、人は 35.9 % | 同上 | Table 3、p. 628 | Wiki→Wiki 71.5; CNN→Wiki 33.2; Human 35.9 |
| DECOR は英語学習者の小論文 100 本から 1,352 の組を作った | https://aclanthology.org/2024.emnlp-main.639/ | §3.1、Table 1 | we constructed 1, 352 (C, S) pairs from the 100 essays. |
| 前の文脈と文の組で、つながるかを判定する | 同上 | §3.1 | context C includes all preceding sentences in the essay up to and including the sentence immediately before S. |
| 人どうしの κ 0.83 | 同上 | §4 | The two annotators achieved a κ value of 0.83 for Incoherence Detection |
| GPT-4o の重み付き F1 はゼロショット 66.56 %、16 例 69.33 % | 同上 | Table 3 | GPT-4 zero 66.56; 16 69.33 |
| 表の GPT-4 は GPT-4o を指す | 同上 | 脚注 2 | Throughout this paper, we employ GPT-4o as the default model unless otherwise specified. |
| 理由を結束性、整合性、関連性に分けた | 同上 | §3.3 | three primary factors contribute to incoherence: Cohesion, Consistency, and Relevance. |
| 小論文では関連性と結束性の問題が多かった | 同上 | §4 | the primary sources of incoherence in these essays are related to Relevance and Cohesion |
| CoheSentia は GPT-3 が書いた 500 段落 | https://aclanthology.org/2023.emnlp-main.324/ | 要旨、§3 | Our benchmark contains 500 automatically-generated and human-annotated paragraphs（§3：GPT-3 to generate a story for each title on the list） |
| CoheSentia の理由も結束性、整合性、関連性 | 同上 | Table 2 | Cohesion / Consistency / Relevance |
| 文ごとの方式の一致は ICC 0.968、段落全体の方式は 0.804 | 同上 | Table 3 | Holistic 0.804; Incremental 0.968 |
| ICC は級内相関係数 | 同上 | §4 | we report the agreement for intraclass correlation (ICC) |
| GPT-3.5 のゼロショットで、段落全体の点数は F1 24 % | 同上 | Table 6 | Holistic P 24 R 24 F1 24 |
| GPT-3.5 のゼロショットで、文ごとの判定は適合率 75 %、再現率 70 %、F1 72 % | 同上 | Table 7 | Table 7: Zero shot on GPT-3.5: Results on coherence detection and reason detection（coherence P 75 R 70 F1 72） |
| 「は」を区別した構文役割（英文要旨） | https://www.jstage.jst.go.jp/article/jnlp/17/1/17_1_1_161/_article/-char/ja/ | 要旨 | refining syntactic roles for a topic marker in Japanese |
| 横野・奥村は、接続関係、参照表現、語彙的連鎖、「は」の構文役割を加えた | https://www.jstage.jst.go.jp/article/jnlp/17/1/17_1_1_161/_article/-char/ja/ | 要旨 | テキスト結束性に寄与する要素である接続関係，参照表現，語彙的結束性，また，より詳細な構文役割の分類を組み込んだモデルを提案し |
| 横野・奥村のモデルは entity grid に基づく | 同上 | 題名 | テキスト結束性を考慮したentity grid に基づく局所的一貫性モデル |
| 語彙的結束性は語彙的連鎖でまとめる | 同上 | 要旨 | 語彙的結束性に関しては，語彙的連鎖を用いたクラスタリングを行う． |
| 朝日新聞の記事を使った | 同上 | §5.2、p. 173 | 朝日新聞コーパスの2003 年分の記事から |
| 無作為の並べ替えで元のモデル 0.687、全ての要素を加えたモデルで 0.719〜0.725 | 同上 | 表14、p. 175 | random: baseline 0.687; ALL-LC(comb) 0.725（no CONJ）、0.719（+CONJ） |
| 2文を入れ替えた課題では 0.532〜0.565 | 同上 | 表14、p. 175 | swap1: 0.532 / 0.544 / 0.560 / 0.565 |
| 6,445 文書、40,067 節ペア | https://www.jstage.jst.go.jp/article/jnlp/27/4/27_889/_article/-char/ja/ | §6.1、p. 909 | 本研究で構築したコーパスは，6,445 文書，40,067 節ペアからなる． |
| 談話関係は、原因と結果のような節と節の意味の関係 | 同上 | §1 | 例(1) の(i) と(ii) は「雨が降っていたのが原因で外出できなかった」という意味的なつながりを持つので，「(i) が原因，(ii) が結果」という談話関係を持つ． |
| 談話関係は下位7種類 | 同上 | 要旨 | 談話関係タグセットは2 階層7 種類とする． |
| 約8割は「談話関係なし」 | 同上 | §6.1、p. 909 | 談話関係タグ付きコーパスは"談話関係なし" が約8 割を占める不均衡コーパスであることが分かる． |
| 専門家3名の Krippendorff の α は 0.861 | 同上 | 表5、p. 910 | 表5 専門家セット，比較セットにおけるKrippendorffのα：専門家セット 0.861 |
| コーパスは京都大学ウェブ文書リードコーパス | 同上 | §5、p. 909 | アノテーションの結果，京都大学ウェブ文書リードコーパス全体の52.1%にあたる20,878 ペアが第1 段階を通過し |

## 関係する内容の距離と、話題の切れ目

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| 5つの文章で、連鎖の語の距離を調べた | https://aclanthology.org/J91-1002/ | §3.2、p. 32 | The five texts were analyzed with respect to distance between clearly related words. |
| 間に2〜3文を挟んでもつながる | 同上 | §3.2、p. 32 | there can be up to two or three intermediary sentences between a word and the preceding element of a chain segment with which it can be linked. |
| 4文以上離れた語は戻りとして働く | 同上 | §3.2、p. 32 | At distances of four or more intermediary sentences, the word is only able to signal a return to an existing chain. |
| 戻りは4〜19文の後 | 同上 | §3.2、p. 32 | Returns happened after between 4 and 19 intermediary sentences in the sample texts. |
| 戻りは脱線の後で元の話題へ戻る箇所に多い | 同上 | §3.2、p. 32 | to existing chains often correspond to intentional boundaries, as they occur after digressions or subintentions |
| TextTiling の類似度の式 | https://aclanthology.org/J97-1003/ | §5、p. 49 | score(i) = Σt wt,b1 wt,b2 / sqrt(Σt w²t,b1 Σt w²t,b2) |
| 重み $w$ はブロックの中の語の頻度 | 同上 | §5、p. 49 | the weights on the terms are simply their frequency within the block |
| 文章を決まった数のトークンで区切り、擬似的な文（トークン列）にする | 同上 | §5.1、p. 49 | The text is subdivided into pseudosentences of a predefined size w (a parameter of the algorithm) rather than using "real" syntactically-determined sentences. |
| 類似度は、境目 $i$ の前後それぞれ $k$ 個のトークン列から成るブロック $b_1, b_2$ で求める | 同上 | §5、p. 49 | how similar the token-sequences from token-sequence i - k to i are to the token-sequences from i + 1 to i + k + 1 |
| 谷の深さの式 | 同上 | §5、p. 50 | score(r) - score(i) is added to score(l) - score(i), and the result is the depth score at i. |
| $l$ と $r$ は、$i$ の左右で類似度が峰になる位置 | 同上 | §5、p. 50 | the program records the lexical score of the token-sequence gap l to the left of i until the score for l - 1 is smaller than the score for l (meaning the top of the peak was found at l). |
| 12 本の記事、7名の読み手 | 同上 | §6.1、p. 53 | judgments were obtained from seven readers for each of 12 magazine articles |
| 正解は3名以上が付けた境目で、各読み手の判定を正解と比べた | 同上 | §6.1、p. 54 | To compute K, each judge's decision was compared to the group decision, where a paragraph gap was considered a "true" boundary if at least three out of seven judges placed a boundary mark there |
| κ の平均は 0.647 | 同上 | §6.1、p. 54 | The average K for these texts was .647. |
| 無作為は 39 % の段落の境目に置く | 同上 | §6.4、p. 56 | A program was written that places a boundary at each potential gap 39% of the time |
| 適合率と再現率：無作為 50 / 51、TextTiling 66 / 75 と 71 / 59、読み手 83 / 71 | 同上 | Table 1、p. 56 | Baseline P 50 R 51; Tiling (B) LC P 66 R 75; HC P 71 R 59; Judges P 83 R 71 |
| LC は境目を多く置く設定、HC は少なく置く設定 | 同上 | §6.4、p. 56 | The results are shown for making both a liberal (LC) and a conservative (HC) number of boundary assignments |
| 読み手の値は全ての読み手と記事の平均 | 同上 | Table 1、p. 56 | Judges shows the average kappa, precision, and recall for all judges averaged over all texts. |
| 段落の区切りは、読みやすく見せるためにも入る | 同上 | §2、p. 34 | Paragraph markings are not always used to indicate a change in discussion, but instead can sometimes be invoked just to break up the physical appearance of the text in order to aid reading (Stark 1988). |
| $k$ は正解の区間の平均の長さの半分 | https://aclanthology.org/J02-1002/ | §1.2、p. 21 | calculated by setting k to half of the average true segment size |
| WindowDiff の式 | 同上 | §3、p. 26 | WindowDiff(ref, hyp) = 1/(N − k) Σ_{i=1}^{N−k} (\|b(ref_i, ref_{i+k}) − b(hyp_i, hyp_{i+k})\| > 0) |
| $b(i,j)$ は境目の数、$N$ は文の数 | 同上 | §3、p. 26 | where b(i, j) represents the number of boundaries between positions i and j in the text and N represents the number of sentences in the text. |
| Wikipedia の目次の節の境目を正解にした 727,746 文書 | https://aclanthology.org/N18-2075/ | §3 | It is a collection of 727,746 English Wikipedia documents, and their hierarchical segmentation, as it appears in their table of contents. |
| $P_k$ は、幅 $k$ の窓の両端が同じ区間に入るかを誤る確率 | 同上 | §5 | Pk is the probability that when passing a sliding window of size k over sentences, the sentences at the boundaries of the window will be incorrectly classified as belonging to the same segment (or vice versa). |
| $P_k$ は小さいほど良い | https://aclanthology.org/J02-1002/ | §1.2、p. 21 | An algorithm that assigns all boundaries correctly receives a score of 0. |
| 22.13 は WIKI-727K の評価データの値 | 同上 | §5、Table 2 | We evaluate our method on the WIKI-727 test set |
| WIKI-727K の $P_k$ はモデル 22.13、無作為 53.09（% の値） | https://aclanthology.org/N18-2075/ | Table 2 | WIKI-727K: Our model 22.13, Random baseline 53.09 |

## まとまりと読み手の理解

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| McNamara ら 1996：予備知識の少ない読み手は結束性の高い文章で助けられ、多い読み手は隙間から得をする（二次引用） | https://doi.org/10.3758/BF03195564 | p. 194 | Readers with less prior knowledge about the science domain are helped by texts with better cohesion, whereas readers with greater science knowledge can benefit from cohesion gaps. |
| 結束性の隙間は、読み手が推論で補うつながり | 同上 | p. 194 | Cohesion gaps require the reader to make inferences using either world knowledge or previous textual information. |
| 宮田ら 2012 で、文を分ける規則（F2）が日本語の読みやすさを下げた | git show ":docs/survey/01_controlled_languages.md"（Official-ASIC-jp） | 4.1 | 日本語の読みやすさは、F2、3、5、7、8、10、12、15、16、17、19、20 で低下が向上を上回り、特に F2、5、7、10、16、17 は 60 % 以上の文で読みにくくなった。 |
| F2 は1文に3節以上を持たせない規則 | 同上 | 4.1 | 1 文に 3 節以上を持たせない（F2） |
| 問題文の文の順の入れ替えで GPT-4-turbo の正解率が 94.1 % から 85.0 % | docs/society/survey/context-order.md | 例、前提、制約の順序 | 元の順 94.1 / 67.3 %、並べ替えた後 85.0 / 51.8 % |

## ドキュメントを分ける単位

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| DITA のトピックは執筆と再利用の基本の単位 | https://docs.oasis-open.org/dita/dita/v1.3/os/part3-all-inclusive/archSpec/base/topicdefined.html | 2.2.1.1 | In DITA, a topic is the basic unit of authoring and reuse. |
| DITA は Darwin Information Typing Architecture | https://docs.oasis-open.org/dita/dita/v1.3/os/part3-all-inclusive/dita-v1.3-os-part3-all-inclusive.html | 表題 | Darwin Information Typing Architecture (DITA) Version 1.3 Part 3: All-Inclusive Edition |
| タイトルと本文を持つ | 同上 | 2.2.1.1 | All DITA topics have the same basic structure: a title and, optionally, a body of content. |
| 単独で理解でき、一つの主題か一つの問いを扱う | 同上 | 2.2.1.1 | It should be short enough to address a single subject or answer a single question |
| 一つの要点に関わる情報のみを入れる（relevancy） | https://faculty.washington.edu/farkas/TC510-Fall2011/Horn-DocsWithFuture.pdf | p. 5 | Include in one chunk only information that relates to one main point based on that information's purpose or function for the reader. |
| 全てのブロックにラベルを付ける | 同上 | p. 4 | Put an informative label or subhead on every chunk of information. |
| 2〜7 個のブロックを map にまとめる | 同上 | p. 6 | another kind of stickiness usually produced by two to seven information blocks working together. |
| まとまりを作る性質を stickiness と呼ぶ | 同上 | p. 5 | Stickiness in its various forms |
| Diátaxis の4種類と4つのニーズ | https://diataxis.fr/ | トップページ | tutorials, how-to guides, technical reference and explanation |
| 命題は一つの意味を持ち、それ以上分けられず、共参照も含めて単独で読める | https://arxiv.org/abs/2312.06648 | §2 | A proposition should be contextualized and self-contained ... to interpret its meaning. |
| 見出しだけを追えば内容と流れがつかめるようにする | docs/md-ref/Official-Docs-JP/解説/Ⅲ_伝わる公用文のために/2_標題、見出しの付け方.md | Ⅲ-2-エ | 見出しだけを読んでいけば、文書の内容と流れがおおよそつかめるようにするとよい。 |
| 結論を最初の段落に置き、具体例や細目は後か別に添える | docs/md-ref/Official-Docs-JP/解説/Ⅲ_伝わる公用文のために/4_文書の構成.md | Ⅲ-4-イ | 具体例、細目等は、後に示すか、分量が多くなるようであれば別途添えるなどの工夫をする。 |
| 書く前に分量の限度を決める | 同上 | Ⅲ-4-オ | 文書は、何文字・何ページ分にするのかを決めてから書き始める。 |

## モジュール分割の指標とドキュメントへの当てはめ

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| 変わりそうな設計の判断を一つずつモジュールに隠す | https://doi.org/10.1145/361598.361623 | Conclusion、p. 1058 | Each module is then designed to hide such a decision from the others. |
| MQ は Modularization Quality で、Bunch の目的関数 | https://doi.org/10.1109/TSE.2006.31 | §2 | The goal of the search is to maximize the value of an objective function, which we call Modularization Quality (MQ). |
| MQ は凝集度と結合度の兼ね合いで分け方を評価する | 同上 | §2.3 | The MQ function is designed to balance the tradeoff between the coupling and cohesion of the individual clusters in the partitioned MDG. |
| MQ は各クラスターの CF の和 | 同上 | §2.3 | the MQ measurement for an MDG partitioned into k clusters is calculated by summing the Cluster Factor (CF) for each cluster |
| $\mu_i$ はクラスターの中の関係、$\varepsilon_{ij}$ はクラスターの間の関係 | 同上 | §2.3 | We refer to the internal edges of a cluster as intraedges (μi), and the edges between two distinct clusters i and j as interedges (εi,j and εj,i, respectively). |
| CF の式（$\mu_i = 0$ なら 0） | 同上 | §2.3 | CFi = 0 (μi = 0); 2μi / (2μi + Σ_{j≠i} (εi,j + εj,i)) otherwise |
| logical coupling は、同じ変わり方をする要素の関係 | https://plg.uwaterloo.ca/~migod/846/papers/gall-coupling.pdf | §4.2 | Logical coupling refers to observed identical change behavior of different elements during system evolution. |
| 20 リリースの交換機のソフトウェア | 同上 | 要旨 | We have developed the approach by working with 20 releases of a large Telecommunications Switching System. |
| 境界をまたいで一緒に変わるなら分け方を見直す | 同上 | §2 | If programs change together across module or subsystem boundaries, the decomposition structure of the application should be reconsidered and possibly restructured. |
| God Class の規則：ATFD > Few、WMC ≥ Very High、TCC < One Third の論理積（二次引用） | https://homepages.dcc.ufmg.br/~figueiredo/disciplinas/lectures/detection-strategy_v01.pdf | p. 2 | Strategy for God Class: AND; ATFD > Few; WMC >= Very High; TCC < One Third |
| ATFD の Few は 5（Schumacher らの設定） | https://www.rose-hulman.edu/class/csse/csse575/Resources/a8-schumacher.pdf | §5.2、R6 | close to the Detection Strategy's minimum threshold for ATFD of 5 |
| ATFD、WMC、TCC の元の語 | https://www.rose-hulman.edu/class/csse/csse575/Resources/a8-schumacher.pdf | §4.3.1 | (1) weighted method count (WMC), (2) tight class cohesion (TCC),and (3) access to foreign data (ATFD). |
| ATFD は他のクラスの属性を直接使う数、WMC は機能の複雑さ、TCC は凝集度 | 同上 | p. 2 | Class uses directly more than a few attributes of other classes / Functional complexity of the class is very high / Class cohesion is low |
| 企業の2つのプロジェクト | https://www.rose-hulman.edu/class/csse/csse575/Resources/a8-schumacher.pdf | 要旨 | This paper presents results for an empirical study performed in a commercial environment. |
| 再現率 100 %、適合率 71 % | 同上 | §5.2、R4 | this results in a recall of 100% for the automatic detection ... This results in a precision of 71%. |
| ATFD のしきい値を 5 から 10 にすると適合率 100 % | 同上 | §5.2、R6 | Increasing the god class detection strategy's threshold for ATFD to 10 would result in a precision of 100% for automatic detection. |
| 人どうしの一致は κ −0.02 と 0.48 | 同上 | §5.1、R2 | an agreement of -2% / The calculated Kappa is 48% in this case. |
| 人同士の一致は低かった | 同上 | §5.1、R2 | The results show that the agreement on the identification of god classes was low among the subjects in the studies. |
| Khan らは Java の API ドキュメント 1,000 件に5種類の問題を付けた | https://arxiv.org/abs/2102.08486 | 要旨 | We create a benchmark dataset of 1,000 API documentation units |
| 778 件に一つ以上の問題 | 同上 | §II-C | We found that 778 documentations (almost 78%) of our dataset contain at least one smell. |
| ラベルを付けた2名の κ 0.83 | 同上 | §II-A、Table I | both the authors reached a perfect agreement level with Cohen's Kappa Coefficient of 0.83. |
| bloated は説明が長すぎる問題 | 同上 | §II-B | the documentation whose description (of an API element type) is verbose or excessively elaborate. |
| fragmented は情報が多くのページや節に散らばる問題 | 同上 | §II-B | the information of documentation (related to an API element) is scattered (i.e., fragmented) over too many pages or sections. |
| bloated の規則は説明の長さを使う | 同上 | §IV-A | We use the length of every documentation in order to capture the extensiveness of the bloated documentations. |
| bloated の規則（長さ、90 パーセンタイル）：適合率 0.97、再現率 0.85、F1 0.90 | 同上 | Table II | Bloated 90P: P .97 R .85 F1 .90 |
| fragmented の規則（URL の数）：適合率 0.31、再現率 0.90、F1 0.47 | 同上 | Table II | Fragmented 25P: P .31 R .90 F1 .47 |
| fragmented の規則は URL の数を使う | 同上 | §IV-A | Number of URLs is computed because URLs are hints of possible fragmentation in the documentation. |
| BERT の F1：bloated 0.93、fragmented 0.75 | 同上 | Table V | BERT: Bloated F1 .93; Fragmented F1 .75 |

## 階層の深さと幅

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| Miller 1981：64 項目、2×6、4×3、8×2、64×1、深いほど時間が延びた（二次引用） | https://ktisis.cut.ac.cy/bitstream/20.500.14279/2872/6/Zaphiris2000-Depth_Vs_Breath.pdf | Empirical Studies | As depth increased so did response time to select the desired item. |
| Zaphiris の構造は 64 の末端 | 同上 | Empirical Studies、Method | menu designs of 64 end nodes |
| 2×6 36.0 秒、4×3 32.2 秒、8×2 20.3 秒、4 の後に 16 21.0 秒、16 の後に 4 32.4 秒 | 同上 | Table 1 | 2x6 36.0; 4x3 32.2; 8x2 20.3; 4x1 16x1 21.0; 16x1 4x1 32.4 |
| Larson & Czerwinski の3構造は各 512 項目 | https://www.microsoft.com/en-us/research/publication/web-page-design-implications-memory-structure-scent-information-retrieval/ | Materials、p. 27 | three different categorization structures, each with 512 bottom level nodes. |
| 16×32 は最上位 16、各 32 | 同上 | Materials、p. 27 | 16x32 (16 top-level categories, each with 32 content level categories) |
| 16×32 36 秒、32×16 46 秒、8×8×8 58 秒 | 同上 | Results、p. 28 | 16x32 Avg. RT=36 seconds; 32x16 46 seconds; 8x8x8 58 seconds |

## LLM による一貫性と構造の判定

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| SummEval の coherence の定義（よく構造化された全体） | https://arxiv.org/abs/2007.12626 | §4.3 | the summary should be well-structured and well-organized. |
| 同じ定義（文から文へ積み上げる） | 同上 | §4.3 | The summary should not just be a heap of related information, but should build from sentence to sentence to a coherent body of information about a topic. |
| 専門家は3名 | 同上 | §4.3 | each summary was scored by 5 crowd-sourced and 3 expert workers |
| 2回目は、点数が大きく割れた例を見直した | 同上 | §4.3 | In the second round, annotators were asked to check all examples for which their score of a dimension differed from another annotator by more than 2 points |
| 割れた例は、点数の差が2点を超える例 | 同上 | §4.3 | differed from another annotator by more than 2 points |
| 専門家の α は1回目 0.4132、2回目 0.7127 | 同上 | §4.3 | 0.4132 (first round of expert annotations); 0.7127 (second round) |
| G-Eval の coherence の Spearman：GPT-4 0.582、GPT-3.5 0.440 | https://arxiv.org/abs/2303.16634 | Table 1 | G-EVAL-4 0.582; G-EVAL-3.5 0.440 |
| Naismith らは英語試験の回答 500 件 | https://aclanthology.org/2023.bea-1.32/ | §3.2 | Of the original 500 responses |
| QWK は二次の重み付き κ | 同上 | §2 | Quadratic Weighted Kappa (QWK) |
| GPT-4 と人の QWK 0.78〜0.82 | 同上 | Table 1 | QWK 0.81 (rating-rationale), 0.82 (rationale-rating), 0.78 (rating-only) |
| 人どうしの QWK 0.93 | 同上 | §3.2 | 0.72 exact agreement and 0.93 QWK |
| 特徴量の回帰の QWK 0.39 | 同上 | Table 1 | Human-baseline model QWK 0.39 |
| GPT-4 と人の Spearman は 0.79〜0.82 | 同上 | Table 1 | Spearman's rho 0.82 / 0.82 / 0.79 |
| 太字やリストの有無が違い、ほかは同じ応答の組 | https://aclanthology.org/2025.acl-long.1308/ | §3 | preference pairs containing two responses that are identical except for this pattern |
| GPT-4 Turbo の勝率：太字 89.5 %、リスト 75.75 % | 同上 | Table 2 | GPT-4 Turbo: Bold 89.5, List 75.75 |
| 人の選好のデータでリストを含む割合は 38.84 % 対 31.67 % | 同上 | Table 1 | LMSYS-Arena Human: List Preferred 38.84, Unpreferred 31.67 |
| 人の選好のデータは LMSYS-Arena | 同上 | Table 1 | LMSYS-Arena, Labeller Type: Human |
| LLM の指摘の適合率は翻訳の誤りで 0.05〜0.2 | docs/translation/survey/review.md | LLM が出す指摘の多さと見逃し | 精度は 0.05〜0.2 程度 |

## これから確かめる問い

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| DeStefano & LeFevre 2007 は本文も要旨も取得できなかった | https://doi.org/10.1016/j.chb.2005.08.012 | — | 出版社のページは 403 を返し、Semantic Scholar の要旨は出版社の意向で空だった（log.md） |
