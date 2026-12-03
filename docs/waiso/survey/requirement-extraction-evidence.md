# 要求事項の抽出と検査：出典の記録

[requirement-extraction.md](requirement-extraction.md) に記載した数値と主張の出典である。

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| Directives Part 2 の第 9 版は 2021 年の版で、2021-10-01 より後に登録した原案に当てはまる | [ISO/IEC Directives Part 2:2021 の改訂履歴付き版](https://www.cta.tech/media/1ebl2xah/iso-iec-directives-part-2.pdf) | まえがき | 「applicable to all enquiry drafts and to all final drafts registered after 2021-10-01」 |
| 表 3〜7 にない動詞の形は、条項に使用しない | 同上 | 7.1 | 「verbal forms that are not defined in Table 3 to Table 7 shall not be used for the expression of provisions」 |
| 要求の動詞の形 | 同上 | 表 3 | shall、shall not。is to、is required to、has to、is not allowed ほか |
| 推奨、許可、可能性と能力、外部の制約の動詞の形 | 同上 | 表 4〜7 | should、may、can、must |
| must は、要求の意味を有しない外部の制約を示す | 同上 | 3.3.8 の注記 2 | 「Use of the word "must" does not imply that the external constraint referred to is a requirement」 |
| 要求の定義 | 同上 | 3.3.3 | 「objectively verifiable criteria to be fulfilled and from which no deviation is permitted」 |
| まえがき、序文は要求を含まない | 同上 | 12.2、13.2 | 「The Foreword is an informative element. It shall not contain requirements」 |
| 適用範囲は要求、許可、推奨を含まない | 同上 | 14.5 | 「The Scope shall not contain requirements, permissions or recommendations.」 |
| 定義は要求の形を取らず、要求を含まない | 同上 | 16.5.6 | 「A definition shall not take the form of, or contain, a requirement.」 |
| 注記、例、脚注は要求を含まない | 同上 | 24.5、25.5、26.5 | 「Notes shall not contain requirements (e.g. use of "shall", see Table 3)」 |
| EARS は CS-E から要求を取り出すときに作成した | [Mavin ら 2009](https://ccy05327.github.io/SDD/08-PDF/Easy%20Approach%20to%20Requirements%20Syntax%20(EARS).pdf) | 要旨、3 節 | 「The ruleset was applied whilst extracting aero engine control system requirements from an airworthiness regulation document.」 |
| EARS の一般の形と 5 種類の型 | 同上 | 4.1〜4.7 節 | 〈optional preconditions〉〈optional trigger〉 the 〈system name〉 shall 〈system response〉 |
| 要求の数と語数の平均 | 同上 | 表 2 | 36.0 → 47.0、36.9 → 25.6 |
| 5 種類の問題は書き換えた後に確認されなかった | 同上 | 5 節 | 「Against five of the criteria, the interpretations contain none of the problems present in the raw requirements.」 |
| 標本は 36 件で、高い水準の安全の要求に限った | 同上 | 6 節 | 「The sample size was small, consisting of only 36 original requirements.」 |
| 意味役割と取り出しの規則 | [Abualhaija ら 2024](https://arxiv.org/abs/2311.13871) | 表 1、22 ページ | Action、Actor、Object、Condition、Constraint、Beneficiary |
| 規制のコンプライアンスでは適合率を優先する | 同上 | 3.3 節、27 ページ | 「precision takes precedence in the context of regulatory compliance」 |
| Reg2Req の条項の識別は GPT-5 の zero-shot | [Reg2Req](https://arxiv.org/abs/2607.04448) | III-B 節 | 「operationalize it using a zero-shot prompt executed by GPT-5」 |
| 条項の数 | 同上 | IV-A 節 | GDPR 398 条項、EU AI Act 574 条項 |
| 条項の識別の結果 | 同上 | 表 I | F1 0.815、0.779。再現率 0.867、0.871 |
| SetFit との比較 | 同上 | 表 II | 0.822 対 0.705（n = 195） |
| 迷いやすい 3 種類の条項に指示を追加した | 同上 | III-B 節 | 「rights and permissions clauses, exception clauses, and clauses lacking explicit modal verbs」 |
| 識別の段を外すと完全さが下がった | 同上 | IV-D 節 | 「requirement completeness (GDPR: −1.23, EU AI Act: −1.23)」 |
| 条文の参照の抽出 | 同上 | 表 V | 適合率 99.49 %、100.00 %。再現率 84.48 %、87.43 % |
| Tagliaferro らの抽出の再現率 | [Tagliaferro ら 2026](https://arxiv.org/abs/2604.18228) | 5.2 節 | 「The recall of the captured GT requirements is 60.6%, with 28 out of the total 71 requirements not mapped」 |
| UPPAAL で構文を検査し、LLM（大規模言語モデル）で意味を判定した | 同上 | 5.2 節、RQ3 | 69 件（95.8 %）が通った。34.7 % → 77.8 % |
| ObliQA の質問の数と規制の数 | [RIRAG](https://arxiv.org/abs/2409.05677) | 要旨、3 節 | 27,869 問、40 本 |
| 義務の文の分類器の学習データ | 同上 | 4 節、Step 3 | GPT-4-turbo-1106 の zero-shot で作成し、LegalBERT を微調整した |
| 29148 は一つ一つの要求の特性と集合の特性を区別する | [Femmer ら 2017](https://arxiv.org/abs/1611.08847) | 3.2 節 | 「quality characteristics for a set of requirements, such as completeness or consistency」 |
| 9 特性の内容 | [Lubos ら 2024](https://arxiv.org/abs/2408.10886) | 表 I | Appropriate、Complete、Conforming、Correct、Feasible、Necessary、Singular、Unambiguous、Verifiable |
| においの検出の方法 | [Femmer ら 2017](https://arxiv.org/abs/1611.08847) | 4.2〜4.3 節 | 品詞、語形の解析、語の一覧と見出し語化 |
| においごとの適合率 | 同上 | 5 節、表 7 | 主観的な語 0.96。0.70〜0.81。約 0.5。3〜4 件に 1 件 |
| 平均の適合率と再現率 | 同上 | 要旨 | 「an average precision of 59% at an average recall of 82%」 |
| 代名詞の適合率が一番低い | 同上 | 5 節 | 「The smell detection for vague pronouns showed the lowest precision.」 |
| Lubos らのモデルと設定 | [Lubos ら 2024](https://arxiv.org/abs/2408.10886) | IV-D 節 | Llama 2 70B、temperature = 0.01 |
| 正解は 4 人以上の多数決 | 同上 | IV-E 節 | 「evaluated by at least four individuals」 |
| 要求の数 | 同上 | IV-C 節 | Stopwatch 10、DigitalHome 63 |
| $\kappa$ | 同上 | 表 III | 0.4028、0.7545、0.0486、0.2223 |
| 適合率と再現率 | 同上 | 表 VI | 0.50、0.8929、0.1257、0.7414 |
| LLM の支援で、においの検出の正確さが下がった | [Broccia ら 2026](https://arxiv.org/abs/2608.21298) | 要旨 | 「LLM support negatively affects smell detection accuracy」、34 人 |
| 弱い語のデータと一覧 | [Unterbusch・Vogelsang 2026](https://arxiv.org/abs/2601.01952) | 4.1 節 | 23 語、1,266 件（633 件ずつ） |
| 使用したモデル | 同上 | 4 節 | gpt-4.1-mini |
| 欠陥の見逃しの損失が大きいので、再現率を重く確認する | 同上 | 5 節 | 「Because missing a true defect is more costly than flagging a benign case, recall is especially important」 |
| 弱い語の判定の結果 | 同上 | 表 2 | 0.573、0.997。0.679、0.972。BERT 320 件で 0.635、0.804 |
| GB/T-Bench の規模 | [GB/T-Bench](https://arxiv.org/abs/2608.06312) | 要旨 | 488 本、7,306 件、25 種類 |
| 単独の LLM と人の CMCS | 同上 | 要旨、Main Results | 0.3280、0.6640 |
| GB/T-Reviewer の CMCS | 同上 | 要旨、Main Results | 0.5094、単一のプロンプトから 0.1909 上がった |
| CMCS の定義 | 同上 | 付録 | $\mathrm{MCS}_i = r_i \exp(-\lambda m_i)$ に過剰な指摘の罰を掛け、正解の数で重み付けした平均 |
| GPT-5.5 の観点ごとの再現率 | 同上 | 表 3 | 0.7194、0.8181、0.4166、0.1909、0.4389 |
| 引用規格の検査は固定の規則で行う | 同上 | 表 14 | 「The normative-reference scanner is primarily deterministic」 |
| 構成と書式の誤りは規則で、意味の誤りは LLM で追加した | 同上 | GB/T-Bench Construction | 「structural and formatting errors are generated through deterministic rules」 |
| 人の 2 群の一致 | 同上 | GB/T-Bench Construction | 観点 96.33 %、$\kappa$ = 0.947 |
| プログラムの検査を外すと再現率と CMCS が下がった | 同上 | Ablation Study | 「removing Rule/Local Scanners consistently decreases Recall, CMCS, and DMTR_10」 |
| 専門のエージェントを外すと CMCS は約 0.44 | 同上 | Ablation Study | 「CMCS decreasing to approximately 0.44」 |
| Arora らはテンプレートをパターンの照合に変えた。4 件の事例 | [Arora ら 2015](https://orbilu.uni.lu/handle/10993/20940) | 要旨 | 2 種類のテンプレート、4 件の事例 |
| WASo-JP の $P$ の語のうち、用法で意味が変わる語の扱い | [formalization.md](../../society/formalization.md) | 「ルールの分類の方法」 | 「用法で意味が変わる $P$ の語（強調の「のみ」など）……は、$W'$ のエディターが判定する」 |

## 経緯

- 2026-11-21：docs/waiso/requirements.md、docs/organize/formalization.md、docs/society/formalization.md、docs/waiso/survey/method.md を参照した。
- 論点 1 は、ISO/IEC Directives Part 2、Mavin ら 2009、Abualhaija ら 2024、Reg2Req、Tagliaferro ら 2026、RIRAG で調査した。ISO のサイトの Directives は HTTP 403 で取得できず、ANSI のリンクも PDF を返さなかった。CTA が公開する第 9 版の改訂履歴付き版を参照した。改訂の印の付いた文は、改訂後の文を使用した。
- 論点 2 は、Lubos ら 2024、Femmer ら 2017、Unterbusch・Vogelsang 2026、GB/T-Bench、Broccia ら 2026 で調査した。Broccia らは要旨だけを参照した。29148 の本文は参照していない。9 特性は Lubos らの表 I から、集合の特性は Femmer らの 3.2 節から写した。
- 論点 3 は、GB/T-Bench の表 14 とアブレーション、Tagliaferro らの段の構成、Unterbusch・Vogelsang の 2 段の形から導いた。Arora ら 2015 は本文が限定公開で、要旨だけを参照した。
- Reg2Req が引く XTRAREG の正解率（81.8 %、85.7 %）は、二次の引用なので使用しなかった。
- Azeem・Abualhaija 2024 の DPA の検査（F2 86.7 %、89.7 %）と、Alhoshan ら 2023 の zero-shot の要求の分類（F1 0.66〜0.80）は本文を参照したが、分量の最大値のため本文から外した。
- GB/T-Bench の表 3 は、PDF から取り出した文字の並びが崩れていた。見出しの列の順（DSTR、DSCP、DNMS、DTER、DNREF）と各行の 5 個の値を突き合わせて、GPT-5.5 の行を写した。
- レビュー 19 の 2 回目の指摘で、「研究の分野の傾向」の節を削った。この節は、後の節が使用しない副次的な情報であった。削った数値は、Zhao ら 2021 の 404 本（検出 26.22 %、分類 19.73 %、抽出 17.03 %、道具 130 個のうち公開 15 個）と、Zadenoori ら 2025 の 74 本（規制と法令の入力 7 本、zero-shot 44 %、few-shot 29 %）である。
- レビュー 19 の 4 回目の指摘で、標題を「要求事項の抽出と検査」に改めた。$\kappa$ と CMCS に説明を添え、研究ごとの判定の分担の方法を箇条書きにした。
