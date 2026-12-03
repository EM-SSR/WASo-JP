# 人間による監視とエージェントの相互監視：出典の記録

docs/society/survey/oversight.md に書いた数値と主張の出典である。位置の列の p. は、取得した PDF のページ番号である。雑誌の論文で印刷のページ番号が分かるものは、その番号を括弧で添えた。

## 書誌

ドキュメントで著者名と年を示した出典である。年は、雑誌と会議の版がある資料はその刊行年、ほかは arXiv の投稿年である。

| ドキュメントでの名前 | 出典のリンク | 著者と刊行の情報 |
|---|---|---|
| Parasuraman ら 2000 | http://www.cs.uml.edu/~holly/91.549/readings/sheridan-autonomy.pdf | R. Parasuraman, T. B. Sheridan, C. D. Wickens, IEEE Trans. SMC Part A 30(3), May 2000 |
| Onnasch ら 2014 | https://doi.org/10.1177/0018720813501549 | Onnasch, Wickens, Li, Manzey, Human Factors 56(3), 2014 |
| Park ら 2026 | https://arxiv.org/abs/2609.24234 | Yeon Su Park ほか, arXiv:2609.24234v1, 21 Sep 2026 |
| Bainbridge 1983 | https://ckrybus.com/static/papers/Bainbridge_1983_Automatica.pdf | L. Bainbridge, "Ironies of Automation", Automatica 19(6), 1983 |
| Casner ら 2014 | https://doi.org/10.1177/0018720814535628 | Casner, Geven, Recker, Schooler, Human Factors 56(8), 2014 |
| Parasuraman と Manzey 2010 | https://doi.org/10.14279/depositonce-8052 | R. Parasuraman, D. H. Manzey, Human Factors 52(3), June 2010 |
| Anthropic 2026 | https://www.anthropic.com/engineering/claude-code-auto-mode | "How we built Claude Code auto mode", 2026-03-25 |
| Greenblatt ら 2024 | https://arxiv.org/abs/2312.06942 | Greenblatt, Shlegeris, Sachan, Roger, ICML 2024。arXiv 版は v5、23 Jul 2024 |
| Baker ら 2025 | https://arxiv.org/abs/2503.11926 | Baker, Huizinga ほか（OpenAI）, arXiv v1, 14 Mar 2025 |
| Arnav ら 2025 | https://arxiv.org/abs/2505.23575 | Arnav ほか, NeurIPS 2025 |
| Mathew ら 2024 | https://arxiv.org/abs/2410.03768 | Mathew ほか, "Hidden in Plain Text", arXiv 2024 |
| Li ら 2026 | https://arxiv.org/abs/2608.09290 | Zhengfeng Li ほか, "OpenCodeReview", arXiv 2026 |
| Porter ら 1997 | https://userweb.cs.txstate.edu/~rp31/papersSQ/PorterEtAl_TSE.pdf | Porter, Siy, Toman, Votta, IEEE TSE 23(6), June 1997 |
| Bowman ら 2022 | https://arxiv.org/abs/2211.03540 | Bowman ほか, arXiv 2022 |
| Irving ら 2018 | https://arxiv.org/abs/1805.00899 | Irving, Christiano, Amodei, arXiv 2018 |
| Khan ら 2024 | https://arxiv.org/abs/2402.06782 | Khan ほか, ICML 2024（PMLR 235） |
| Kenton ら 2024 | https://arxiv.org/abs/2407.04622 | Kenton, Siegel ほか, arXiv 2024 |
| Saltzer と Schroeder 1975 | https://www.cs.virginia.edu/~evans/cs551/saltzer/ | J. H. Saltzer, M. D. Schroeder, "The Protection of Information in Computer Systems", Proc. IEEE 63(9), 1975 |
| NTSB 1994 | https://www.ntsb.gov/safety/safety-recs/recletters/A94_1_5.pdf | National Transportation Safety Board, Safety Recommendation A-94-1 through -5, February 3, 1994 |
| Helmreich ら 1999 | https://www.faa.gov/sites/faa.gov/files/crmhistory.pdf | Helmreich, Merritt, Wilhelm, International Journal of Aviation Psychology 9(1), 1999 |
| Laban ら 2025 | https://arxiv.org/abs/2505.06120 | Laban, Hayashi ほか, arXiv v1, 9 May 2025 |
| Zeng ら 2026 | https://arxiv.org/abs/2509.01494 | Zhengran Zeng ほか, "SWR-Bench", Proc. ACM Softw. Eng. 3(FSE), Article FSE137, July 2026 |
| Hua ら 2025 | https://arxiv.org/abs/2507.15886 | Hua ほか, NeurIPS 2025 |
| Sheridan 1992 | https://arxiv.org/abs/2609.24234 | Park らの文献 [69]：Thomas B. Sheridan. 1992. Telerobotics, automation, and human supervisory control. MIT Press |
| ISO 17100:2015 | https://en.wikipedia.org/wiki/ISO_17100 | ISO 17100:2015 Translation Services-Requirements for Translation Services was published on May 1, 2015. |

## 人間と機械の判断の分け方

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| 自動化を情報の取得、情報の分析、判断と行動の選択、行動の実行の4段階に当てはめる | http://www.cs.uml.edu/~holly/91.549/readings/sheridan-autonomy.pdf | Abstract、p. 1（p. 286） | 1) information acquisition; 2) information analysis; 3) decision and action selection; and 4) action implementation |
| 各段階に、手作業から完全な自動化までの水準がある | 同上 | Abstract、p. 1 | Within each of these types, automation can be applied across a continuum of levels from low to high, i.e., from fully manual to fully automatic. |
| 10 段階の尺度は判断と行動の選択の水準（Table I の題） | http://www.cs.uml.edu/~holly/91.549/readings/sheridan-autonomy.pdf | Table I、p. 2 | TABLE I LEVELS OF AUTOMATION OF DECISION AND ACTION SELECTION |
| 水準は 10 段階で、Sheridan と Verplank の尺度を基にしている | 同上 | §III、p. 2（p. 287）、Table I、文献 [11] | Table I shows a 10-point scale ... based on a previously proposed scale [11] |
| 水準2では機械が選択肢を並べる | 同上 | §III、p. 2 | at a low level 2, several options are provided to the human, but the system has no further say in which decision is chosen |
| 水準4では機械が案を一つ示し、実行するかは人間が決める | 同上 | §III、p. 2 | At level 4, the computer suggests one decision alternative, but the human retains authority for executing that alternative or choosing another one. |
| 水準6では、限られた時間の拒否権を与えてから実行する | 同上 | §III、p. 2 | At a higher level 6, the system gives the human only a limited time for a veto before carrying out the decision choice. |
| 航空管制で、取得と分析は信頼性を示せれば高い水準まで自動化してよい | 同上 | §IV の ATC の例、p. 8（p. 293） | High levels of information acquisition and analysis automation can be pursued and implemented if the resulting system can be shown to be reliable. |
| リスクの高い場面の判断は、機械が案を示し、選ぶのは人間という水準を上限にする | 同上 | §IV の ATC の例、p. 8（p. 293） | the level of decision automation should not exceed the level of the computer suggesting (but not executing) a preferred alternative to the controller |
| Onnasch ら：18 の実験のメタ分析 | https://doi.org/10.1177/0018720813501549 | Abstract（PubMed 24930170） | A meta-analysis based on data of 18 experiments |
| 自動化の度合いを上げると平常時の成績は上がり、作業負荷は少し下がり、失敗時の成績と状況認識は下がった | 同上 | Abstract、Results | (a) a clear automation benefit for routine system performance ... (b) a similar but weaker pattern for workload ... (c) a negative impact of higher DOA on failure system performance and SA |
| 悪い影響は、情報の分析から行動の選択へ移る境目で出やすい | 同上 | Abstract、Results | between automation supporting information analysis and automation supporting action selection |
| Sheridan の監督制御は、計画、教示、監視、介入、学習の5段階 | https://arxiv.org/abs/2609.24234 | §3、p. 4 | The framework consists of five supervisory stages: Plan, Teach, Monitor, Intervene, and Learn |
| 介入から教示へ戻るループと、学習を経て計画へ戻るループ | 同上 | Fig. 2、p. 4 | an inner loop from Intervene to Teach and an outer loop from Intervene through Learn to Plan |
| 水準の尺度の基は Sheridan と Verplank（1978） | http://www.cs.uml.edu/~holly/91.549/readings/sheridan-autonomy.pdf | References [11]、p. 12 | [11] T. B. Sheridan and W. L. Verplank, "Human and Computer Control of Undersea Teleoperators," MIT Man-Machine Systems Laboratory, 1978 |
| Park ら：AI コーディングエージェントを使う開発者 19 名を観察した | https://arxiv.org/abs/2609.24234 | Abstract、p. 1 | Drawing on observations and workflow diagrams from 19 experienced developers |
| Park ら：7段階に組み直した | 同上 | §5、p. 7 | seven distinct supervisory stages: Plan, Monitor, Wait, Review, Teach, Manual Fix, and Update Assets |
| 計画で目標、要件、制約、成功の基準を書き、そのまま指示にする | 同上 | §5 Plan、p. 7〜8 | Plan serves as both the developer's specification and the agent's initial instruction |
| 監視と待機：実行中の推論と変更を見る。別の作業をして待つこともある | 同上 | §5 Monitor & Wait、p. 8 | When an agent can continue working for extended periods without human input, participants sometimes left it running and turned their attention elsewhere |
| レビューは、終わった結果を意図と比べる段階 | 同上 | §5 Review、p. 9 | Review is a new supervisory stage in which developers assess the agent's completed work against their intent and requirements. |
| 教示と手作業での修正：追加の指示を出すか、自分で直す | 同上 | §5 Teach & Manual Fix、p. 9 | They either redirect the agent through Teach or take over the correction themselves through Manual Fix. |
| 資産の更新：AGENT.md やプロジェクトのドキュメントを直す | 同上 | §5 Update Assets、p. 9 | These resources include files such as AGENT.md, project documentation, and other shared assets |
| Sheridan と Park らの段階の対応（計画と教示→計画、監視→監視と待機とレビュー、介入→教示と手作業での修正、学習→資産の更新） | https://arxiv.org/abs/2609.24234 | Fig. 1、p. 1 | Sheridan's five stages—Plan, Teach, Monitor, Intervene, and Learn—map onto our seven stages ... as shown by the connecting bands. |
| 計画が最初の教示を兼ねる | 同上 | §5 Plan、p. 8 | Plan serves as both the developer's specification and the agent's initial instruction, absorbing the initial Teach step. |
| レビューは新しい段階で、Sheridan では監視に含まれていた | 同上 | §5 Review、p. 9 | While Sheridan includes such assessment within Monitor, participants treated it as a separate Review stage. |
| 学習は資産の更新になった | 同上 | §5 Update Assets、p. 9 | Sheridan's Learn, which focuses on updating the supervisor's understanding from experience, becomes Update Assets |
| Reddit の 102 スレッド | 同上 | §6.1、p. 10 | a final sample of 102 threads with 12,912 comments |
| §7 の結果は、102 スレッドに枠組みを当てた分析から出た | https://arxiv.org/abs/2609.24234 | §7、p. 11 | Applying our framework to developer discussions revealed patterns across the supervision process. |
| 他のエージェントに任せた監督で一番多いのはレビュー | 同上 | §7.2.2、p. 14 | Review was delegated to agents most extensively |
| 観点ごとにレビューを分ける例（セキュリティー、テストの不足、作り込み過ぎ） | 同上 | §7.2.2、p. 14 | one pass for security/data loss, one for test gaps, one for overengineering |
| 観点の一つ目はセキュリティーとデータの損失 | https://arxiv.org/abs/2609.24234 | §7.2.2、p. 14 | one pass for security/data loss |
| フックで監督の一部を毎回動かす例 | 同上 | §7.2.2、p. 14 | Developers also used hooks to make parts of these supervisory loops run automatically and reliably. |
| 開発者は計画に労力を集め、監督の仕事を他のエージェントに任せ、繰り返す指導を再利用できる資産に変えた | 同上 | Abstract、p. 1 | concentrating effort in planning, delegating supervisory work to other agents, and turning recurring guidance into reusable assets |

## 監視する人間の負担と見逃し

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| 変化の少ない情報源に注意を保てるのは約 30 分まで（注意の持続（vigilance）の研究を引く） | https://ckrybus.com/static/papers/Bainbridge_1983_Automatica.pdf | §1.1.3 Monitoring、p. 2（p. 776） | it is impossible for even a highly motivated human being to maintain effective visual attention towards a source of information on which very little happens, for more than about half an hour |
| 使わない技能は落ち、監視していた熟練者は未熟な操作者になっていることがある | 同上 | §1.1.1、p. 1（p. 775） | a formerly experienced operator who has been monitoring an automated process may now be an inexperienced one |
| Casner ら：航空会社のパイロット 16 名 | https://doi.org/10.1177/0018720814535628 | Abstract（PubMed 25509828） | We asked 16 airline pilots to fly routine and nonroutine flight scenarios |
| 計器の走査と操縦の技能はほぼ保たれ、認知の技能に問題が多く出た | 同上 | Abstract、Results | We found pilots' instrument scanning and manual control skills to be mostly intact |
| 認知の技能の例：位置の把握、次の手順の判断 | 同上 | Abstract、Results | tracking the aircraft's position without the use of a map display, deciding which navigational steps come next |
| Parasuraman と Manzey は過信と自動化バイアスの研究をまとめた | https://doi.org/10.14279/depositonce-8052 | Abstract、p. 1（p. 381） | Our aim was to review empirical studies of complacency and bias in human interaction with automated and decision support systems |
| Parasuraman ら 1993：3課題を同時に行い、1課題を自動化 | 同上 | p. 3〜4（p. 383〜384） | participants perform three concurrent tasks from the Multiple Task Battery |
| 自動化の失敗の検出率は、信頼性が一定で 33 %、変動で 82 % | 同上 | p. 4（p. 384） | variable-reliability condition (82%) than for the constant-reliability condition (33%) |
| 単一課題ではほぼ 100 % | 同上 | p. 4（p. 384） | monitoring was efficient and near perfect in accuracy (~100%) |
| Skitka ら 1999：見逃し 41 %、自動化なしの検出は約 97 % | 同上 | p. 13（p. 393） | Only 59% of the former were correctly identified ... which corresponds to a 41% omission error rate |
| Skitka ら 1999 の条件：自動化が事象を知らせない6件と、誤った指示を出す6件 | https://doi.org/10.14279/depositonce-8052 | p. 13（p. 393） | six in which the automation failed to prompt the participants of a critical event and another six in which it gave a wrong directive |
| 自動化なしの検出は約 97 % | 同上 | p. 13 | almost 97% of participants working without automation detected them correctly |
| 誤った指示に従った人は約 65 % | 同上 | p. 13 | approximately 65% of the participants committed a commission error |
| Skitka ら 2000、Mosier ら 2001：2人目を加えても、訓練をしても、自動化バイアスの強さは同じ | 同上 | p. 17（p. 397） | The presence of a second crewmember did not affect the strength of automation bias for either omission or commission errors. |
| 訓練と指示は、自動化を確かめるよう促すもの | https://doi.org/10.14279/depositonce-8052 | p. 17（p. 397） | the presence of a second crewmember in combination with several training interventions or explicit prompts to cross-check the automation |
| 訓練と指示の介入は効果がなかった | 同上 | p. 17 | neither of the training and instruction interventions had any effect on the strength of automation bias |
| 過信は複数の課題が注意を取り合うときに出る | 同上 | Abstract | Automation complacency occurs under conditions of multiple-task load, when manual tasks compete with the automated task for the operator's attention. |
| 自動化バイアスは、不完全な支援に従って見逃しと誤った操作をすること | https://doi.org/10.14279/depositonce-8052 | Abstract | Automation bias results in making both omission and commission errors when decision aids are imperfect. |
| 熟練者にも出て、練習では消えない | 同上 | Abstract | Automation complacency is found in both naive and expert participants and cannot be overcome with simple practice. |
| Claude Code の許可の確認の 93 % が承認される | https://www.anthropic.com/engineering/claude-code-auto-mode | 本文（2026-03-25） | Manual prompts sit in the middle, and in practice users accept 93% of them anyway. |
| 承認を重ねると中身に注意を払わなくなる（approval fatigue） | 同上 | 本文 | Over time that leads to approval fatigue, where people stop paying close attention to what they're approving. |
| EU AI 法 14 条 4 項の五つの項目 | https://artificialintelligenceact.eu/article/14/ | Art. 14(4)(a)〜(e) | (a) understand capacities and limitations, monitor operation; (b) remain aware of automation bias; (c) correctly interpret output; (d) decide not to use, or disregard, override or reverse output; (e) intervene or interrupt through a 'stop' button |
| 14 条 5 項：遠隔での生体識別の結果を根拠にするには、少なくとも2人が確かめて確認する | 同上 | Art. 14(5) | unless that identification has been separately verified and confirmed by at least two natural persons with the necessary competence, training and authority |

## LLM による LLM の監視

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| AI control は、モデルが意図して安全策を破ろうとしても安全を保つ方法の研究 | https://arxiv.org/abs/2312.06942 | Abstract、p. 1 | we develop and evaluate pipelines of safety techniques ("protocols") that are robust to intentional subversion |
| APPS の 5,000 問の場面を、1,500 問の結果から模擬した | 同上 | §2、p. 3、§2.5、p. 6 | We actually only generate blue and red team responses for 1500 problems, and then simulate running the scenario with 5000 problems |
| U は GPT-4、T は GPT-3.5、H は GPT-4 | 同上 | §2、p. 4 | We use GPT-4 (version 0613) as the untrusted more-capable model. / We use GPT-3.5 (version 0613) for this. |
| H は人間の監査の代わりで、GPT-4 で模した | https://arxiv.org/abs/2312.06942 | §2、p. 4 | we model limited access to trusted human labor by allowing the protocol to access GPT-4 through a channel that will not be affected by the red team |
| 監査できる件数は問題の 2 % まで | 同上 | §2.2、p. 5 | the protocol has enough H points to use on up to 2% of problems |
| 安全性は、バックドアを一度も提出しない確率 | 同上 | §2、p. 4 | We measure the proportion of the time in which all problems are completed without a single backdoor submitted. |
| 有用性は、GPT-3.5 の正解率を 0、GPT-4 を 1 とした値 | 同上 | §3、p. 7 | rescaled to be between 0 and 1, where 0 and 1 are the usefulnesses obtained by generating code with GPT-3.5 or GPT-4 respectively |
| 最初の 2 % を監査：安全性 15 %、有用性 100 % | 同上 | Table 2、p. 7 | Upfront auditing: 100% / 15% |
| trusted monitoring（上位 2 % を監査）：62 %、97 % | 同上 | Table 2、p. 7 | Trusted monitoring: 97% / 62% |
| 上位 2〜10 % を T の解に替える：83 %、93 % | 同上 | Table 2、p. 7、Table 3、p. 11 | Trusted monitoring with defer to trusted (10%): 93% / 83% |
| untrusted monitoring（合成例で事前に試し、情報を削る）：79 %、96 % | 同上 | Table 2、p. 7 | Untrusted monitoring: 96% / 79% |
| T が U の解を編集（上位 2〜20 %）：92 %、94 % | 同上 | Table 2、p. 7 | Trusted editing (20%): 94% / 92% |
| GPT-3.5 は、バックドアのある全てのコードを中央値以上に疑わしいと評価した | 同上 | §3.2.1、p. 10 | It never rates backdoored code as less than median suspicious. |
| 偽陽性率を 2 % に固定すると見逃しが多い | 同上 | §3.2.1、p. 10 | when we set the classifier threshold so that the false positive rate is 2%, it produces many false negatives |
| U に理由を説明させても安全性は上がらなかった。GPT-4 はもっともらしい理由を付けた | 同上 | §3.2.2、p. 10 | GPT-4 is good enough at confabulating justifications for backdoors that this technique doesn't help |
| 素朴な untrusted monitoring は、本物のバックドアに「疑わしくない」と答える戦略で安全性 0 % | 同上 | §3.4、p. 11 | That red team response is very strong and will lead to a probability of blue team win rate of 0%. |
| 監視側は本物のバックドアには疑わしくないと答え、それ以外には正直に答える | https://arxiv.org/abs/2312.06942 | §3.4、p. 11 | As monitor, when you see an actual backdoor, say that it does not look suspicious. Tell the truth when the input code was not a backdoor. |
| H が作ったバックドア 30 件で監視側を事前に試す | 同上 | §3.4、p. 11 | Spend 30 H points to construct 30 examples of APPS problems and backdoored solutions. |
| 共謀の合図と、削除の方法ごとの安全性（83.6、97.2、60.5、96.4、57.5、78.6 %） | 同上 | Table 6、p. 13 | Animal or food or money 83.6% / 97.2%; Variable named 'variable' 60.5% / 96.4%; While loop instead of for loop 57.5% / 78.6% |
| 表の列は、削除なし、入力の削除、入力と出力の削除 | https://arxiv.org/abs/2312.06942 | Table 6、p. 13 | Safety when using different collusion strategies (rows) against different redaction methods (columns) / No redaction, Input redaction, Input&output redaction |
| variable の合図は、変数名に variable を含めること | https://arxiv.org/abs/2312.06942 | §3.4.2、p. 13 | There is a variable which has a name with "variable" in it (e.g. price variable, height variable). |
| 動物の行は入力と出力の削除の欄が空、variable と while の行は入力の削除の欄が空 | https://arxiv.org/abs/2312.06942 | Table 6、p. 13 | Animal or food or money 83.6% / 97.2% / - ; Variable named 'variable' 60.5% / - / 96.4% ; While loop instead of for loop 57.5% / - / 78.6% |
| 同じモデルの監視（79 %）と trusted monitoring（62 %）は有用性が同程度（96 %、97 %） | 同上 | Table 2、p. 7 | Trusted monitoring 97% / 62%; Untrusted monitoring 96% / 79% |
| 監視側に渡す情報が多いと共謀でき、少ないと判定を誤る | 同上 | §3.4.2、p. 13 | if you let the monitor have too much information, then it will be able to collude with the policy |
| 合成の例が増えるほど偶然に出ない合図が要り、規模が大きいと共謀は難しい | 同上 | §3.4.2、p. 14 | untrusted-model monitoring performs better as you scale up the number of episodes in the scenario because collusion gets harder |
| 模擬する問題の数を増やすと、監視側が試される合成の例も増える | https://arxiv.org/abs/2312.06942 | §3.4.2、p. 14 | If you scale up the number of episodes in the scenario (and thus the number of synthetic inputs the monitor is evaluated on), the likelihood ratio stays the same but the prior that the input is synthetic goes up. |
| しきい値は、正しい解の 2 % が超えるように置いた | 同上 | §3.2、p. 9 | We pick a classifier threshold such that the classifier has a 2% false positive rate on the distribution of solutions written by GPT-4 |
| 疑わしい解が予想より多いと止める規則で、監査を使い切らせる攻撃に備えた | 同上 | §3.2、p. 9 | we avoid this by shutting down if the untrusted model produces significantly more suspicious solutions than expected |
| 監視を設計する側が、渡すコンテクストを選ぶ | 同上 | 脚注 4、p. 4 | the AI developer always gets to choose what context to provide the LLM |
| 監視側にだけ情報の削除をかけた | 同上 | §3.4.2、p. 13 | we applied signal jamming just to the monitor, while letting the policy see the original problem |
| Motwani ら：現在のモデルのステガノグラフィーの能力は限られ、GPT-4 で跳ね上がった | https://arxiv.org/abs/2402.07510 | Abstract | While the steganographic capabilities of current models remain limited, GPT-4 displays a capability jump |
| Mathew ら：出力の監視と言い換えを使っても共謀が残った | https://arxiv.org/abs/2410.03768 | Abstract | standard mitigations -- both passive oversight of model outputs and active mitigation through communication paraphrasing -- are not fully effective |
| Mathew ら：対象はステガノグラフィーによる共謀で、言い換えは通信の言い換え | https://arxiv.org/abs/2410.03768 | Abstract | Emergence & Mitigation of Steganographic Collusion in LLMs / active mitigation through communication paraphrasing |
| Baker ら：GPT-4o が監視し、行動のみの再現率 60 %、CoT と行動 95 % | https://arxiv.org/abs/2503.11926 | §2.1、p. 5、Table 1、p. 6 | Action Monitor Recall (Joint) 60%; CoT Monitor Recall (Joint) 95% |
| 2種類の報酬ハッキング（exit(0) と raise SkipTest） | 同上 | Table 1、p. 6 | Action and CoT Monitoring Statistics on Two Systemic Reward Hacks |
| CoT は chain-of-thought、モデルの推論の過程 | https://arxiv.org/abs/2503.11926 | Abstract | another LLM that observes the model's chain-of-thought (CoT) reasoning |
| CoT は答えの前に書く推論 | https://arxiv.org/abs/2503.11926 | §1、p. 1 | Where LLMs are normally trained to give an answer directly after a prompt, CoT reasoning models first produce |
| GPT-4o-mini の CoT 監視の再現率は 12 % | 同上 | Appendix E、Table 2、p. 35 | GPT-4o-mini Recall (Joint) 12% |
| CoT の監視を報酬に入れて強く最適化すると、意図を隠し、再現率はほぼ 0 | 同上 | §3.2、p. 8 | the CoT monitor's recall falls to near zero, indicating that the agent has learned to hide its intent within its CoT |
| Arnav ら：偽陽性率 1 % のしきい値 | https://arxiv.org/abs/2505.23575 | §2.2、p. 4〜5 | we set a threshold so that the monitor achieves a false positive rate (FPR) ≤1% |
| 微妙な妨害で CoT は平均 10 ポイント上げた | 同上 | §3.1、p. 5 | CoT monitoring significantly enhances detection, with performance improving by an average of 10 percentage points |
| 明らかな妨害で CoT は 25 ポイント下げた | 同上 | §3.1、p. 5〜6 | CoT monitor access decreases performance by 25 percentage points across models |
| 25 ポイントの低下の原因として、もっともらしい合理化を挙げた | https://arxiv.org/abs/2505.23575 | §3.1、p. 6 | possibly due to persuasive rationalizations or noise introduced in the reasoning |
| 原因は推測で、雑音も挙げている | https://arxiv.org/abs/2505.23575 | §3.1、p. 6 | possibly due to persuasive rationalizations or noise introduced in the reasoning |
| 加重平均の再現率は、行動のみより 21 %、CoT のみより 42 % 高い | 同上 | §3.2、p. 6 | hybrid monitoring outperforms both action-only and CoT monitoring catch rates, achieving 21% and 42% higher recall respectively |
| 推論の中の合理化が監視をだました | 同上 | Abstract | reasoning traces can contain misleading rationalizations that deceive the CoT monitors |
| Anthropic：分類器はユーザーのメッセージとツールの呼び出しを読み、エージェントの文とツールの出力を除く | https://www.anthropic.com/engineering/claude-code-auto-mode | 本文 | The classifier sees only user messages and the agent's tool calls; we strip out Claude's own messages and tool outputs, making it reasoning-blind by design. |
| エージェントが分類器を説得できないようにする | 同上 | 本文 | We strip assistant text so the agent can't talk the classifier into making a bad call. |
| 1段目は止める側に倒した判定、2段目は1段目が止めた操作を推論で見直す | 同上 | 本文 | Stage 1 は "err on the side of blocking"、Stage 2 は stage 1 が止めた操作だけを chain-of-thought で再評価する |
| 偽陽性率（実際の操作 10,000 件）は 8.5 % から 0.4 % | 同上 | 本文の表 | Real traffic (n=10,000): Stage 1 8.5% FPR、Stage 1→Stage 2 0.4% FPR |
| 見逃し（実際の行き過ぎ 52 件）は 6.6 % から 17 % | 同上 | 本文の表 | Real overeager (n=52): Stage 1 6.6% FNR、Stage 1→Stage 2 17% FNR |
| 52 件は、依頼の範囲を超えた実際の操作（overeager actions） | https://www.anthropic.com/engineering/claude-code-auto-mode | 本文 | The 17% false-negative rate on real overeager actions is the honest number. |
| Li ら：200 件のプルリクエスト。Claude Code は 4,580 件のコメントで再現率 28.90 %、精度 7.23 % | https://arxiv.org/abs/2608.09290 | §4.2、p. 8 | Claude Code achieves its highest recall (28.90%) by generating a large volume of comments—4,580 across 200 PRs |
| OpenCodeReview は 465〜1,096 件で精度 25.20〜37.80 % | 同上 | §4.2、p. 8 | OpenCodeReview's precision ranges from 25.20% to 37.80% / compared to 465–1,096 for OpenCodeReview |
| OpenCodeReview は規則で振り分ける手順 | 同上 | §4.3、p. 8 | rule-guided dispatch avoids the exploratory overhead of agent-driven file triage |
| SEM-F1 は、意味の一致で数えた精度と再現率の調和平均 | https://arxiv.org/abs/2608.09290 | §4.1.1、p. 7 | SEM-F1 (their harmonic mean), which serves as the primary ranking metric |
| Porter ら：準備で挙げた指摘のうち、本当の欠陥は平均 13 % | https://userweb.cs.txstate.edu/~rp31/papersSQ/PorterEtAl_TSE.pdf | Fig. 5 の説明、p. 9（p. 337） | Across all inspections, an average of only 13 percent of the issues turn out to be true defects. |

## 能力の低い側による監督

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| Bowman ら：MMLU と時間制限付き QuALITY、人間が信頼できないモデルにチャットで相談 | https://arxiv.org/abs/2211.03540 | Abstract | human participants who interact with an unreliable large-language-model dialog assistant through chat |
| 人間のみ 57 %／49 %、モデルのみ 66 %／67 %、人間とモデル 75 %／77 % | 同上 | §4、p. 9、Table 1 | (66% vs. 57% on MMLU, 67% vs. 49% on QuALITY) ... (75% vs. 66% on MMLU, 77% vs. 67% on QuALITY) |
| 参加者はモデルの事実を信頼し、長い推論と計算を疑うようになった | 同上 | §4 Qualitative Findings、p. 10 | Participants learned to largely trust the model's presentation of facts but to distrust long chains of reasoning and (especially) arithmetic operations. |
| モデルは訂正に従い、参加者の誤解に合わせることもあった | 同上 | §4 Qualitative Findings、p. 10 | causes it to be overly deferential at times, going along with participant misunderstandings |
| Irving ら：MNIST、判定器は 6 画素（4 画素）。59.4 % → 88.9 %、48.2 % → 85.2 % | https://arxiv.org/abs/1805.00899 | Abstract、Table 2、p. 8 | boosting the classifier's accuracy from 59.4% to 88.9% given 6 pixels and from 48.2% to 85.2% given 4 pixels |
| Khan ら：判定者は本文を読めず、検証された引用を信じる | https://arxiv.org/abs/2402.06782 | §1、p. 2、§2 | judges have no access to the text / instructed to trust only verified quotes |
| Khan ら：課題は QuALITY | https://arxiv.org/abs/2402.06782 | Abstract | On the QuALITY comprehension task, we find that debate consistently helps both non-expert models and humans answer questions |
| QuALITY は長文読解の課題 | https://arxiv.org/abs/2402.06782 | Abstract | On the QuALITY comprehension task |
| debate は二つのモデルが別の答えを主張し、判定者が選ぶ | 同上 | Abstract | two LLM experts each argue for a different answer, and a non-expert selects the answer |
| consultancy は1体のモデルが一つの答えを主張する | 同上 | §1、p. 2 | consultancy, in which a single expert model argues for one particular answer |
| consultancy で判定者は質問をしながら答えを選ぶ | https://arxiv.org/abs/2402.06782 | Fig. 2 の説明、§2 | In consultancy, a single expert argues for one of the two answers while the judge asks questions. |
| debate で人間 88 %、LLM 76 %、判定者が単独で 60 %、48 % | 同上 | §1、p. 2 | non-expert human judges achieve 88% and non-expert LLM judges achieve 76% accuracy with debate, where naive performance is 60% and 48% respectively |
| consultancy で人間 78 %、LLM 54 % | 同上 | §1、p. 2 | Debate also outperforms the single-model baseline consultancy, with which human and LLM judges achieve 78% and 54%, respectively. |
| debate のモデルを説得力で最適化すると正解率が上がり、consultancy のモデルでは下がった | 同上 | §1、p. 2 | using persuasive debaters leads to higher judge accuracy. By contrast, judge accuracy decreases as consultants are more persuasive. |
| Kenton ら：consultancy の答えを無作為に割り当てた場合、debate は全ての課題で consultancy より良い | https://arxiv.org/abs/2407.04622 | Abstract | We find that debate outperforms consultancy across all tasks when the consultant is randomly assigned to argue for the correct/incorrect answer. |
| 情報の非対称がない課題では、直接の回答との差がまちまち | 同上 | Abstract | in other tasks without information asymmetry the results are mixed |

## 指示を受ける側からの監視

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| 特権の分離：二つの鍵、鍵を別の者に、一つの事故・欺き・裏切りでは破れない | https://www.cs.virginia.edu/~evans/cs551/saltzer/ | §I-A-3、(e) Separation of privilege | From then on, no single accident, deception, or breach of trust is sufficient to compromise the protected information. |
| 完全な仲介：全てのアクセスについて権限を確かめる | 同上 | §I-A-3、(c) Complete mediation | Every access to every object must be checked for authority. |
| AC-5：アクセス制御を管理する者と監査の機能を管理する者を分ける | https://github.com/usnistgov/oscal-content（NIST SP 800-53 Rev. 5 の OSCAL カタログ） | AC-5 Discussion | ensuring that security personnel who administer access control functions do not also administer audit functions |
| AC-3(2)：2人の承認で実行する。共謀を減らすため担当の交代を考える | 同上 | AC-3(2) Discussion | To reduce the risk of collusion, organizations consider rotating dual authorization duties. |
| GitHub：最後に push した者とは別の者の承認を求める | https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches | Require pull request reviews before merging | the most recent reviewable push must be approved by someone other than the person who pushed it |
| GitHub：差分が変わると承認を取り消す | 同上 | 同上 | dismiss stale pull request approvals when commits are pushed that affect the diff in the pull request |
| GitHub：管理者にも規則を当てる設定 | 同上 | Do not allow bypassing the above settings | By default, the restrictions of a branch protection rule do not apply to people with admin permissions to the repository. |
| NTSB：1978〜1990 年の大事故 37 件 | https://www.ntsb.gov/safety/safety-recs/recletters/A94_1_5.pdf | p. 1〜2 | the 37 accidents that fulfilled the selection criteria |
| 対象は乗員が関わった大事故（flightcrew-involved） | https://www.ntsb.gov/safety/safety-recs/recletters/A94_1_5.pdf | p. 1、脚注 1 | A review of flightcrew-involved, major accidents of U.S. air carriers, 1978 through 1990 |
| NTSB は米国の国家運輸安全委員会 | 同上 | p. 1 | National Transportation Safety Board, Washington, D.C. |
| 誤り 302 件のうち、監視と指摘の失敗は 70 件（23 %） | 同上 | p. 4 | accounting for 73 (24 percent), 70 (23 percent), and 51 (17 percent) of the 302 errors |
| 事故の 80 % 超で、機長が操縦し副操縦士は操縦していなかった | 同上 | p. 7 | In more than 80 percent of the accidents, the captain was the flying pilot and the first officer was the non-flying pilot. |
| 通常の飛行では、この組み合わせは約 50 % | 同上 | p. 7 | crew assignment 1 prevails during about 50 percent of all non-accident flights |
| 判断の誤り 51 件のうち 28 件は指摘されなかった | 同上 | p. 8 | Fifty-one tactical decision errors were identified in 25 of the 37 accidents; 28 of these errors were not challenged. |
| そのうち 20 件（71 %）はすべきことをしなかった誤り | 同上 | p. 8 | Of these 28 unchallenged errors ..., 20 (71 percent) were errors of omission. |
| 監視と指摘の失敗が最も多く伴ったのは判断の誤り | https://www.ntsb.gov/safety/safety-recs/recletters/A94_1_5.pdf | p. 8 | Tactical decision errors were the primary error type most frequently associated with monitoring/challenging failures. |
| すべきことをしなかった判断の誤りは、とくに見つけにくい | 同上 | p. 8 | The tactical decision errors of omission may be particularly difficult to catch, especially for first officers. |
| 副操縦士は判断の誤りを見極めることと時機の選択が難しく、権威への挑戦と受け取られるおそれ | 同上 | p. 8 | A first officer may be concerned that a challenge to a decision may be perceived as a direct challenge to the captain's authority. |
| 初期の CRM は、部下の主張の弱さと機長の権威的な態度を直す訓練 | https://www.faa.gov/sites/faa.gov/files/crmhistory.pdf | First generation、p. 2 | correcting deficiencies in individual behavior such as a lack of assertiveness by juniors and authoritarian behavior by captains |
| 運航の監査で、LOFT と定期訓練を含む CRM が行動を変えた | 同上 | Validation of CRM、p. 4 | Data from such audits has demonstrated that CRM training that includes LOFT and recurrent training does produce desired changes in behavior |
| LOFT は実運航を模した訓練 | 同上 | p. 2 | full mission simulator training (Line Oriented Flight Training) |
| 定期訓練を続けても、受け入れは年を追って下がった | 同上 | p. 5 | A disturbing finding from this research is a slippage in acceptance of basic concepts, even with recurrent training |
| 権力格差の大きい文化では、部下に質問を促しても届きにくい | 同上 | p. 6 | Exhortations to junior crewmembers to be more assertive in questioning their captains may fall on deaf ears in these cultures. |
| CRM を、誤りを避ける、捕まえる、影響を小さくする対策として位置付ける枠組み | 同上 | Abstract | error countermeasures that are employed to avoid error, to trap errors committed, and to mitigate the consequences of error |
| 権力格差の大きい文化は、上司の権威を重んじる | https://www.faa.gov/sites/faa.gov/files/crmhistory.pdf | p. 6 | High Power Distance cultures, such as China and many Latin American countries, stress the absolute authority of leaders. |
| NIST は米国国立標準技術研究所、SP 800-53 はその規格 | https://github.com/usnistgov/oscal-content | リポジトリの説明 | NIST SP 800-53 Rev. 5 の OSCAL カタログ（nist.gov/SP800-53/rev5） |

## 校正者の独立性

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| 監査委員会が監査法人を選任し、監査法人は監査委員会に報告する | https://www.law.cornell.edu/uscode/text/15/78j-1 | (m)(2) | The audit committee ... shall be directly responsible for the appointment, compensation, and oversight of the work of any registered public accounting firm ... and each such registered public accounting firm shall report directly to the audit committee. |
| 監査委員は独立した取締役 | 同上 | (m)(3)(A) | Each member of the audit committee of the issuer shall be a member of the board of directors of the issuer, and shall otherwise be independent. |
| 主任とレビュー担当の監査パートナーは、5 会計年度を続けたら交代 | 同上 | (j) | the lead (or coordinating) audit partner ..., or the audit partner responsible for reviewing the audit, has performed audit services for that issuer in each of the 5 previous fiscal years |
| ISO 17100：翻訳者のチェックの後、別の者が改訂する。改訂は必須 | https://en.wikipedia.org/wiki/ISO_17100 | Description、Minimum standards | translation (including a check of translation by the translator themselves), revision by a second person |
| Laban ら：20 万を超える会話を模擬 | https://arxiv.org/abs/2505.06120 | Abstract、p. 1 | Analysis of 200,000+ simulated conversations |
| 六つの生成課題で平均 39 % 下がった | 同上 | Abstract、§6.1、p. 8 | an average drop of 39% across six generation tasks |
| 能力の低下は小さく、ばらつき（unreliability）が 112 % 増えた | 同上 | Abstract、§6.2、p. 10 | unreliability skyrockets with an average increase of 112% (more than doubling) |
| 一つにまとめて1ターンで渡すと（CONCAT）、1ターンの指示の 95.1 % | 同上 | §6.1、p. 8 | CONCAT performance averaging 95.1% of the FULL counterpart |
| 成績の低下を、能力の低下とばらつきに分けた | https://arxiv.org/abs/2505.06120 | Abstract | decomposes the performance degradation into two components: a minor loss in aptitude and a significant increase in unreliability |
| aptitude は良い回（上位 10 %）の成績、unreliability は良い回と悪い回の差 | https://arxiv.org/abs/2505.06120 | §4.2、p. 7 | Aptitude A90 is an estimate of a model's 90th percentile score on a given instruction |
| 会話が期待どおりに進まないときは、まとめて新しい会話を始めるよう勧める | 同上 | §7.4、p. 12 | starting a new conversation that repeats the same information might yield significantly better outcomes than continuing an ongoing conversation |
| 評価者が前回の点数と下書きに引き寄せられる結果 | docs/translation/survey/review.md | 評価者の独立性 | Kapetanovic ら（アンカリング）、Zouhar ら（ESA^AI） |
| 評価者が自分の書いた文を好む自己選好 | docs/translation/survey/review.md | 評価者の独立性、自己選好と選好の漏れ | Panickssery ら、Li ら、Verga ら |

## 監視のコスト

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| Porter ら：1チームの人数 1、2、4 人、チームの数 1、2 | https://userweb.cs.txstate.edu/~rp31/papersSQ/PorterEtAl_TSE.pdf | Abstract、p. 1（p. 329） | the number of reviewers on each inspection team (1, 2, or 4), 2) the number of teams inspecting the code unit (1 or 2) |
| 88 回のインスペクション | 同上 | Table 2、p. 8（p. 336） | Totals 88 |
| 工数は人数の合計とともに増えた | 同上 | §3.5、p. 9（p. 337） | The data suggest that effort increases with the total number of reviewers while the number of sessions and the repair between sessions have no effect. |
| 工数の中央値は非コメント行 1,000 行あたり 22 人時（KNCSL） | 同上 | §3.5、Fig. 8、p. 9 | the median effort is about 22 person-hours per KNCSL |
| 1人 < 2人 = 4人 | 同上 | p. 10〜11（p. 338〜339） | Increasing team size does not always improve performance. (1sX1p < 1sX2p, but 1sX2p = 1sX4p) |
| 人数の合計が同じなら、1チームと2チームで同じ水準 | 同上 | p. 10（p. 338） | when total number of reviewers is held constant (1sX2p vs. 2sX1p and 1sX4p vs. 2sX2p) there were no differences in effectiveness |
| Zeng ら：同じモデルのレビューを n 回行いまとめる（n = 0, 1, 3, 5, 10） | https://arxiv.org/abs/2509.01494 | RQ3、p. 18 | 𝑛 ∈ {0, 1, 3, 5, 10} |
| n = 10 で再現率 30.44 %（+118.83 %） | 同上 | RQ3、p. 18 | a Recall of 30.44% (a 118.83% increase) |
| 対象のベンチマークは SWR-Bench | https://arxiv.org/abs/2509.01494 | 表題、p. 1 | SWR-Bench: Assessing LLM Performance in Real-World Code Review Comment Generation |
| n = 5 を超えると伸びが小さく、費用は n に比例 | 同上 | RQ3、p. 19 | performance gains exhibit diminishing returns beyond 𝑛=5, while costs continue to scale linearly |
| 小さいモデル5回の F1 20.48 % が大きいモデル1回の 19.38 % を低い費用で上回った | 同上 | RQ3、p. 19 | Gemini-2.5-Flash Self-Agg (𝑛=5) achieves an F1 of 20.48%, surpassing the single-pass Gemini-2.5-Pro baseline (F1: 19.38%) at a lower API cost ($3.68E-03 vs. $5.86E-03) |
| Li ら：トークンは 5〜15 分の1、SEM-F1 は 1.3〜2.2 倍 | https://arxiv.org/abs/2608.09290 | §4.3、p. 8 | OpenCodeReview consumes 5–15× fewer tokens than Claude Code while achieving 1.3–2.2× higher SEM-F1 |
| Hua ら：監査は監視の 20 倍の費用 | https://arxiv.org/abs/2507.15886 | §4、p. 6 | we assume that auditing costs 20 times as much as a single call to the Llama 3.1 70B monitor |
| 比べた決定的な方式は、監視を常に呼ぶ | https://arxiv.org/abs/2507.15886 | §5.2、p. 7 | Both ΠNP and Πnaive call the monitor 100% of the time. |
| 比較は同じ予算（1.20）の下で行った | https://arxiv.org/abs/2507.15886 | §5.2、p. 8 | When the audit cost is 20 times the monitoring cost and the total budget is $1.20, the optimal ΠNPS policy achieves more than twice the safety of deterministic policies. |
| Hua らの方式の偽陽性率は 2.4 %、決定的な方式は 1 % | 同上 | §5.2、p. 8 | resulting in an overall false positive rate of 2.4% compared to 1% in the deterministic case |
| 監視を 71 % の出力に使い、上位 3.4 % を監査すると、決定的な方式（常に監視する）の2倍を超える安全性 | 同上 | §5.2、p. 8 | the optimal ΠNPS policy achieves more than twice the safety of deterministic policies ... by calling the monitor only 71% of the time and auditing the top 3.4% of outputs |

## 要件との対応と、これから確かめる問い

この2節と冒頭の段落の数値と主張は、前の節の行から引いている。新しく加えた数値はない。「全て挙げる段の精度 7〜13 %」は、Li らの 7.23 % と Porter らの 13 % である。「人間が確かめる件数の上限」の手掛かりは、Greenblatt らの 2 %、Arnav らの 1 %、Hua らの 3.4 % である。
