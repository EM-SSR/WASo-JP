# WAISO-Auth の要件：管理システムと管理 GUI

## 範囲

このファイルは、[requirements.md](requirements.md) の節「管理システムと管理 GUI」の内容である。requirements.md の字数が、構造の規則 F-1 の最大値（14,000 字）を超えたので、この節を requirements-gui.md に分割した。

## 管理システムと管理 GUI

Auth は、society/plugins.py が読み込むプラグインとして、WASo-JP harness の管理システムにつながる。Auth は、WASo-JP harness（[docs/society](../society/formalization.md)）と WAISO（[docs/waiso](../waiso/README.md)）が既に有する仕組みを使用する。依頼の要件と、それに該当する仕組みは次のとおりである。

| 依頼の要件 | 該当する仕組み |
|---|---|
| 人間が、localhost の管理 GUI から作業をオーケストレーションする。チャットの画面は、インターフェースの一つである | 管理 GUI。人間は相互監視の外から監督する（[docs/society/decisions.md](../society/decisions.md) の決定 1） |
| どのコンテクストをどのエージェントが担当しているかを、階層で見せる | 管理 GUI が示すエージェントの親子と、各エージェントが有するコンテクストの ID |
| メインエージェントが markdown のファイルを連結し、一つのコンテクストにする。重要で抽象的なことを先に、局所的で具体的なことを後に置く | コンテクストの組立て $C_a$。ファイルを段階 $\lambda$ の順に連結する（[docs/society/formalization.md](../society/formalization.md)） |
| サブエージェント同士は、管理システムを通して通信する | `waso_send` と `waso_post` |
| 通信、管理システムへの記載、チャットへの文は、検閲を通す。差し戻した後の回は、新しい校正者が参照する | メッセージの検閲の回 |
| 検閲のルールは、強い、弱い、近い、遠いの 4 種類である。種類ごとに別の校正者が判定する | ルールの分類の方法 $S$、$W'$、$N$、$F$ |
| サブエージェントの呼出しを、mermaid のフローグラフで見せる。状態機械の状態は全て見せる | 状態の図 $g_h(M)$ |
| フックは、サブエージェントに使わせる。作成するのと変えるのは人間とメインエージェントである | フックと強制 |

3 個目の依頼も、上の表と同じ要件を挙げる。依頼は、管理 GUI の操作しやすさを、読みやすさよりも強く求める。この要求を検証する合格基準は、調査 operator-gui（[survey/topics.md](survey/topics.md)）の結果から、定式化で決定する。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-30 | 最初の版。[requirements.md](requirements.md) の節「管理システムと管理 GUI」を移した |
