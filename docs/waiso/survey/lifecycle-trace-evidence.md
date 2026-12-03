# lifecycle-trace の出典の記録

[lifecycle-trace.md](lifecycle-trace.md) に書いた数値と主張の出典である。リポジトリーの中の資料は、このファイルからの相対パスでリンクする。

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| 15288:2023 は 30 の工程を 4 群に分類する | [ISO/IEC/IEEE 15288:2023 の例](https://cdn.standards.iteh.ai/samples/81702/5bd543dddf94457488c8cd8871897567/ISO-IEC-IEEE-15288-2023.pdf) | 目次（p. iii〜iv）、6.1〜6.4 | 6.1 に 2、6.2 に 6、6.3 に 8、6.4 に 14 の工程 |
| 15288 は情報項目の名前、形式、内容を規定しない | 同上 | 1 Scope | "This document does not detail information items in terms of name, format, explicit content, and recording media." |
| 15288 はライフサイクルモデルを規定しない | 同上 | 1 Scope | "This document does not prescribe a specific system life cycle model, development methodology, method, modelling approach or technique." |
| 15288:2023 に、工程の成果物と情報項目の例の附属書がある | 同上 | 目次 | Annex B (informative) Example process artefacts and information items |
| 情報項目の定義 | 同上 | 3.18 | "separately identifiable body of information that is produced, stored, and delivered for human use" |
| 工程の成果（outcome）の定義 | 同上 | 3.30 | "observable result of the successful achievement of the process purpose" |
| 15289 は 15288 と 12207 の工程を情報項目に対応付ける | [ISO/IEC/IEEE 15289:2019 の例](https://cdn.standards.iteh.ai/samples/74909/24359dd8f7184f7dbec19eed52a9e9ad/ISO-IEC-IEEE-15289-2019.pdf) | 1 Scope | "This document provides a mapping of processes from the above standards to a set of information items." |
| 15289 の情報項目の型は 7 種類と記録 | 同上 | 目次、7.2〜7.8、9.2 | Description、Plan、Policy、Procedure、Report、Request、Specification、Record |
| 15289 の対応表は箇条 8.3（システム）と 8.4（ソフトウェア）にある | 同上 | 目次 | 8.3 Mapping of information items to the system life cycle |
| 15289 の情報項目は結合と分割ができる | 同上 | 1 Scope | "information items are combined or subdivided consistent with the life cycle model, as needed for project or organizational purposes" |
| 情報項目は、リポジトリーにあれば適合とみなす | 同上 | 5.1 | "information items shall be considered as conforming if they are unpublished but available in a repository for reference" |
| 記録の定義 | 同上 | 3.1.21 | "set of related data items treated as a unit" |
| 報告の定義 | 同上 | 3.1.22 | "information item that describes the results of activities such as investigations, observations, assessments, or tests" |
| 15289:2019 は 15288:2015 と 12207:2017 に基づく | 同上 | Introduction | "This document is based on the life-cycle processes specified in ISO/IEC/IEEE 12207:2017 and ISO/IEC/IEEE 15288:2015." |
| ECSS のレビューは SRR、PDR、CDR、QR、AR、ORR | [ECSS-E-ST-40C Rev.1](../../sources/standards/process/ecss-2025-e-st-40c-rev1-software.pdf) | 4.2.1 | "The reviews relevant to the software engineering processes are the SRR, PDR, CDR, QR, AR, and ORR as defined by ECSS-M-ST-10." |
| ECSS はライフサイクルを規定しない工程のモデルである | 同上 | 4.2.1 | "This Standard is a process model, and does not prescribe a particular software life cycle." |
| ECSS は ISO/IEC 12207 を考慮して作られた | 同上 | Introduction | "The formulation of this Standard takes into account the existing ISO 9000 family of documents, and the ISO/IEC 12207 standard." |
| ECSS の要求ごとの出力は、ファイル、DRD、レビューの組で書く | 同上 | 5.1 | "With each output, the destination file of the output is indicated in brackets, together with the corresponding document DRD (after a comma) and review (after a semicolon)." |
| ECSS の「EXPECTED OUTPUT」の数 | 同上 | 箇条 5（テキストでの数え上げ） | 237 箇所 |
| ECSS の DRL の表は、項目ごとに出すレビューに印を付ける | 同上 | Annex A、Table A-1 | 列は SRR、PDR、CDR、QR、AR、ORR |
| ECSS は要求のトレーサビリティーの完全さを検証させる | 同上 | 5.8.3.2 | "the traceability between system requirements and software requirements is complete" |
| ECSS のトレーサビリティーの行列は DJF に入り PDR に出す | 同上 | 5.8.3.2 | Requirements traceability matrices [DJF, SVR or (SRS and ICD); PDR] |
| NASA の 17 の共通の技術工程は 3 組に分かれる | [NASA SP-2016-6105 Rev2](../../sources/standards/process/nasa-2016-se-handbook-sp-2016-6105.pdf) | 2.1、p. 5 | "There are three sets of common technical processes in NPR 7123.1" |
| NASA の工程 1〜9 は作業、10〜17 は横断の道具 | 同上 | 2.1、p. 5 | "Processes 10 through17 are crosscutting tools for carrying out the processes." |
| KDP は次のフェーズに進めるかを決定する事象である | 同上 | 3.0、p. 17 | "KDPs are the events at which the decision authority determines the readiness of a program/project to progress to the next phase" |
| KDP を通れなかった計画は、再挑戦か中止になる | 同上 | 3.0、p. 17 | "A program or project that fails to pass a KDP may be allowed to try again later after addressing deficiencies that precluded passing the KDP, or it may be terminated." |
| NASA の宇宙飛行の計画のフェーズは 7 個 | 同上 | 3.0、p. 18 | Pre-Phase A、Phase A〜F |
| NASA の SE の成果物は、レビューごとに成熟度を持つ | 同上 | Table 3.0-1、p. 19 | Initial、Preliminary、Baseline、Update、Approve、Final |
| Table 3.0-1 の印は、そのレビューに必須の成果物を表す | 同上 | Table 3.0-1、p. 19 | "** Item is a required product for that review" |
| NASA のトレーサビリティーの定義 | 同上 | 6.2、p. 130 | "Traceability: A discernible association between two or more logical entities such as requirements, system elements, verifications, or tasks." |
| NASA の双方向のトレーサビリティーの定義 | 同上 | 6.2、p. 130 | "The ability to trace any given requirement/expectation to its parent requirement/expectation and to its allocated children requirements/expectations." |
| NASA のハンドブックで 15288 が出るのは参考文献だけである | 同上 | テキストの検索 | "15288" の出現は参考文献の 2 件 |
| Rodriguez らのデータセット | [Rodriguez ら 2023](https://arxiv.org/abs/2308.00229) | Table I | CM1：高水準の要求 → 低水準の要求、候補 265、正解 13 |
| 最初のプロンプトの精度と再現率 | 同上 | IV、Table II | precision of 18% and recall of 46% |
| 理由を書かせたプロンプトの精度と再現率 | 同上 | Table II | 32.4%、92.3% |
| VSM の順位に LLM を加えた MAP | 同上 | Table III | CM1 70.7% → 79.4%、iTrust 44.5% → 44.2%、Dronology (NL) 82.9% → 100%、Dronology (PL) 23.2% → 30.8% |
| 産業の計画の候補のリンクの数 | 同上 | VI | "industrial projects range from 50K to 500K potential trace links" |
| LLM と人間のトレーサーは別の関係を選択する | 同上 | VI-A | "LLMs frequently identify different artifact relationships by than those selected by human tracers." |
| LiSSA は検索と LLM の分類の 2 段で動く | [Fuchß ら 2025（LiSSA）](https://publikationen.bibliothek.kit.edu/1000179816) | 要旨、III | Retrieval-Augmented Generation |
| LiSSA の要求からコードへの平均 F1 | 同上 | Table IV | GPT-4o：検索のみ .230、KISS .312、CoT .322 |
| 大きなプロジェクトでは検索の再現率が下がる | 同上 | IV | Top-40 の検索のみの設定で、JabRef 0.027、TEAMMATES 0.061 |
| アーキテクチャーのモデルの TLR では最先端を超えない | 同上 | IV | "Overall, our approach does not outperform the state-of-the-art approach ArDoCo." |
| 検索のハイパーパラメーターは計画ごとの調整に依存する | [Fuchß ら 2025（Beyond Retrieval）](https://publikationen.bibliothek.kit.edu/1000183058) | 要旨 | "We find that IR performance heavily depends on project-specific hyperparameter tuning." |
| 要求の品質の欠陥が TLR の成績を変える | [Hey と Frattini 2026](https://arxiv.org/abs/2606.11834) | 要旨 | 28 種類の欠陥、189 のユースケース記述、5 種類の TLR の手法 |
| TVR の検証と復元の数値 | [Niu ら（TVR）](https://arxiv.org/abs/2504.15427) | 要旨 | 98.87% accuracy in traceability validation and 85.50% correctness in traceability recovery |
| SysML v2 は 2025 年 9 月に正式版になった | [OMG SysML 2.0](https://www.omg.org/spec/SysML/2.0) | 仕様のページ | Document Status: formal、Publication Date: September 2025 |
| satisfy の宣言は、満たす要素を by の後に書く | [SysML v2 の言語仕様](https://www.omg.org/spec/SysML/2.0/Language/PDF) | 7.21.4 | "The satisfying feature for a satisfy requirement usage can be specified in its declaration, immediately before its body, after keyword by." |
| 検証のケースの結果は判定である | 同上 | 7.24.1 | "A verification case definition is a kind of case definition (see 7.22 ) whose result is a verdict on whether the subject of the case satisfies certain requirements." |
| PROV-DM の entity の定義 | [W3C PROV-DM](https://www.w3.org/TR/prov-dm/) | 5.1.1 | "An entity is a physical, digital, conceptual, or other kind of thing with some fixed aspects" |
| PROV-DM の agent の定義 | 同上 | 5.3.1 | "An agent is something that bears some form of responsibility for an activity taking place, for the existence of an entity, or for another agent's activity." |
| PROV-DM の delegation の定義 | 同上 | 5.3.4 | "Delegation is the assignment of authority and responsibility to an agent ... to carry out a specific activity as a delegate or representative" |
| PROV-DM の association は計画（plan）を持てる | 同上 | 5.3.3 | "It further allows for a plan to be specified" |
| PROV-DM の revision は derivation の一種である | 同上 | 2.2.1.1、5.2.2 | "a revision is a special kind of derivation" |
| PROV-AGENT は PROV の Agent の下位に AIAgent を置く | [Souza ら 2025（PROV-AGENT）](https://arxiv.org/abs/2508.02866) | III | "We extend the abstract W3C PROV Agent by modeling AIAgent as its subclass" |
| PROV-AGENT の呼出しは Prompt を使い ResponseData を生成する | 同上 | III | "Each AIModelInvocation uses a Prompt and a specific AIModel" |
| Magentic-UI の操作の確認は 3 値の分類と LLM の判定の 2 段である | [Mozannar ら 2025（Magentic-UI）](https://arxiv.org/abs/2507.22358) | 6.4 | always irreversible、maybe irreversible、never irreversible |
| 模擬ユーザーで正答率が上がった | 同上 | 7.3 | from a 30.3% task-completion rate to a 51.9% task-completion rate |
| 助けを求めた課題の割合 | 同上 | 7.3 | "Magentic-UI only asks for help from the simulated user in 10% of tasks" |
| 既定の設定では 24 の攻撃の場面がどれも効かなかった | 同上 | 7.5 | "When Magentic-UI was tested with its default configuration, none of the adversarial scenarios were effective." |
| MetaGPT のエージェントはドキュメントで通信する | [Hong ら 2024（MetaGPT）](https://arxiv.org/abs/2308.00352) | 3.2 | "agents in MetaGPT communicate through documents and diagrams (structured outputs) rather than dialogue" |
| MetaGPT と ChatDev の実行可能性 | 同上 | Table 1 | ChatDev 2.25、MetaGPT 3.75（4 が欠陥なし） |
| 役割を追加すると人間の修正の手間が減る | 同上 | Table 3 | Engineer だけ：費用 0.915 ドル、修正 10、実行可能性 1.0。4 役割：費用 1.385 ドル、修正 2.5、実行可能性 4.0 |

## 経緯

1. docs/waiso/requirements.md、method.md、docs/organize/formalization.md を読み、問いを 4 個に分割した。
2. docs/sources/standards/process/ の ECSS と NASA のテキストを grep で検索し、レビュー、成果物、トレーサビリティーの箇所を読んだ。両方とも 15288 との対応表を持たないことを確認した。
3. 15288:2023 と 15289:2019 の本体は有料である。iTeh の例（目次、序文、箇条 1〜5 の一部）を curl で取得し、PyMuPDF でテキストにした。15289 の箇条 8.3 の対応表は、例の範囲の外にある。
4. LLM のトレースリンクの復元は、手掛かりの Rodriguez ら 2023 と LiSSA から始め、同じ研究室の 2 本と、自動車の要求の TVR を加えた。
5. 承認と来歴は、W3C PROV-DM、PROV-AGENT、Magentic-UI を読んだ。成果物でつなぐエージェントの工程の例として MetaGPT を読んだ。
6. INCOSE の Systems Engineering Handbook の第 5 版は有料で、本文を読めなかった。デジタルスレッドの一次資料は読んでいない。この 2 点は、問いの表に移した。
7. ダウンロードしたファイルは、スクラッチパッドの新しいディレクトリーに置き、Python は `-I` を付けて実行した。
