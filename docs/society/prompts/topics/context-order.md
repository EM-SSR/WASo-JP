# コンテクストの連結を調査するための指示

## 担当する要件

このトピックは、docs/society/prompts/surveyor.md の「スキルの要件」のうち、**コンテクストの連結** を担当する。調査では、この要件を次の問題に一般化する。コンテクストに置く情報の順序と強調は、大規模言語モデル（LLM）の出力をどう変えるか。調査エージェントは、この問題の答えから、メインエージェントが markdown ファイルを連結する手順を導く。

要件に記載された次の三つは、研究の結果で確認する。

- 連結の順序で結果が変わる（非可換性）という前提
- 重要で抽象的なことを先に、局所的で具体的なことを後に置く順序
- 重要なことの強調と、内容の強弱の付け方

連結の手順を決定するために、次の三つも調査する。

- 連結するファイルの書式の効果
- フックが追加するコンテクストの位置
- 連結した複数のファイルの指示が食い違うときの扱い

後の定式化に使用するため、コンテクストの連結を式で扱った研究も探す。

## 調査する論点

### 順序の効果

- 順序の効果の大きさ：同じ内容を並べ替えると、LLM の出力はどれだけ変わるか。次の五つに分類して、数値を集める。
  - プロンプトに追加する例（few-shot の例）の順序
  - 推論の前提の順序
  - 指示の位置（資料の前に置く場合と、後に置く場合）
  - 長い資料の中で、答えに必要である情報の位置
  - 指示を記載したファイル同士の順序（例えば、全体の指示書とトピックごとの指示の前後）
- 順序による差の測定の方法：ファイル $f_1, \dots, f_n$ を順序 $\sigma$ で連結したコンテクストを $C_\sigma$ とし、タスクの評価値を $s$ とする。$\oplus$ は連結を表す。差を測定する量の例は、次の幅 $\Delta$ である。

  ```math
  C_\sigma = f_{\sigma(1)} \oplus f_{\sigma(2)} \oplus \cdots \oplus f_{\sigma(n)}, \qquad \Delta = \max_{\sigma} s(C_\sigma) - \min_{\sigma} s(C_\sigma)
  ```

  研究ごとに、$s$ に何を使用し、順序の間の差をどの量で測定したかを集める。同じ順序で繰り返したときのばらつきも集め、$\Delta$ と比べる。評価値に表れない出力の違いを測定した研究も集める。
- 抽象から具体への順序：重要で抽象的なことを先に、局所的で具体的なことを後に置く順序は、研究の結果で支持されるか。
  - 既存の調査には、次の記述がある。2 万トークンを超える資料をプロンプトの先頭付近に置き、質問を最後に置くと、複数の資料を扱うタスクで応答の質が最大 30%上がった。この記述の出典は、Anthropic のプロンプトのドキュメントである。そのドキュメントで、資料と指示のどちらを前に置くかを確認する。その上で、重要で抽象的なことを先に置く順序とこの記述を両立させる条件を調査する。
  - 重要で具体的な情報の位置も調査する。例えば、特定のファイルに当てはまる禁止事項がこれに該当する。

### 強調と強弱

- 強調の効果：強調を付けた箇所の情報を、モデルは出力に反映しやすくなるか。次の方法ごとに、出力で測定した効果の大きさを集める。
  - 太字
  - 大文字
  - 繰り返し
  - XML タグ

  アテンションの重みを直接変える方法（Post-hoc Attention STeering Approach、略して PASTA）は、プロンプトでの強調と比べる対象として集める。強い言い回しで強調した指示について、対象外の場面にモデルが当てはめた例を集める。強い言い回しの例は、「必ず」や MUST である。
- 分量の配分：重要な項目に分量を多く割き、周辺の項目を短く記載すると、出力はどれだけ変わるか。内容に強弱を付ける方法の一つとして調査する。

### 連結の手順

- 書式：連結する markdown ファイルの書き方で、出力はどれだけ変わるか。次の二つを調査する。
  - ファイルの中の書き方（見出しや表の使い方）
  - ファイルの境目の示し方（XML タグで囲むかどうか）
- フックが追加するコンテクストの位置：フックで追加した内容は、連結したコンテクストのどの位置に入るか。
- 指示の階層：連結した複数のファイルの指示が食い違うとき、モデルはどの指示に従うか。次の二つの場合について、別々に調査する。
  - ロールの違う指示：システムプロンプトの指示と、user ロールのメッセージの指示が食い違う場合の優先順位を、研究から集める。
  - 同じロールの指示：同じロールのメッセージの中で前後の指示が食い違う場合に、モデルがどちらに従うかを集める。

### 連結の定式化

- ファイルの連結を演算として式で表した研究はあるか。コンテクストエンジニアリングのサーベイが、コンテクストを構築する手順をどう式で記載しているかも調査する。

## 手掛かり

次の資料は、内容を確認してから使用する。

| 資料 | 関係する論点 |
|---|---|
| Lu ら 2022 "Fantastically Ordered Prompts and Where to Find Them" | 順序の効果の大きさ、順序による差の測定の方法 |
| Zhao ら 2021 "Calibrate Before Use" | 順序の効果の大きさ |
| Chen ら 2024 "Premise Order Matters in Reasoning with Large Language Models" | 順序の効果の大きさ |
| Liu ら 2023 "Instruction Position Matters in Sequence Generation with Large Language Models" | 順序の効果の大きさ、抽象から具体への順序 |
| Hsieh ら 2024 "Found in the Middle" | 順序の効果の大きさ |
| Levy ら 2024 "Same Task, More Tokens" | 順序の効果の大きさ |
| Zhang ら 2023 "Tell Your Model Where to Attend: Post-hoc Attention Steering for LLMs"（PASTA） | 強調の効果 |
| Anthropic のプロンプトのドキュメント（XML タグの使い方、強い言い回しの指示についての記述） | 強調の効果 |
| Sclar ら 2024 "Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design" | 書式 |
| He ら 2024 "Does Prompt Formatting Have Any Impact on LLM Performance?" | 書式 |
| Claude Code のフックのドキュメント | フックが追加するコンテクストの位置 |
| Wallace ら 2024 "The Instruction Hierarchy" | 指示の階層 |
| Zhang ら 2025 "IHEval: Evaluating Language Models on Following the Instruction Hierarchy" | 指示の階層 |
| Mei ら 2025 "A Survey of Context Engineering for Large Language Models" | 連結の定式化 |

## 既存の調査で扱ったもの

次の研究は、既存の調査で扱った。調査エージェントは、これらの研究を、調査のドキュメントの中でファイル名と節を示して参照する。次の表のうち、split-translation.md の節は、どちらも「マルチエージェントでの入力の分割の方法と指示」の下にある。

| 研究 | ファイル | 節 |
|---|---|---|
| Anthropic "Effective context engineering for AI agents" | docs/translation/survey/split-translation.md | 「Anthropic の二つの記事」 |
| Anthropic のプロンプトのドキュメント（長い資料と質問を置く位置） | docs/translation/survey/split-translation.md | 「Anthropic の二つの記事」 |
| Liu ら "Lost in the Middle" | docs/translation/survey/split-translation.md | 「長い入力と、関係の薄い入力の害」 |
| Shi ら "Large Language Models Can Be Easily Distracted by Irrelevant Context"（Grade-School Math with Irrelevant Context、略して GSM-IC） | docs/translation/survey/split-translation.md | 「長い入力と、関係の薄い入力の害」 |
| Chroma "Context Rot" | docs/translation/survey/split-translation.md | 「長い入力と、関係の薄い入力の害」 |
| Zheng ら 2023 "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena"（位置バイアス） | docs/survey/04_verifiers_and_context.md（Official-ASIC-jp の調査） | 「2 評価者としての LLM の偏り」 |
