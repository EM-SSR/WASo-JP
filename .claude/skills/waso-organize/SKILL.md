---
name: waso-organize
description: プロジェクトの構造（工程、成果物、ディレクトリー、ファイル、コメント、識別子）を、docs/organize/rules.md の番号付きの規則で検査し、ECSS-E-ST-40C のレビューで区切った工程の成果物を管理する。ディレクトリーを作るとき、コードやドキュメントを追加するとき、工程の成果物を準備するときに使う。WASo-JP の管理システムと管理 GUI を共有する。
---

# プロジェクトの構造化

設計は docs/organize/formalization.md、規則は docs/organize/rules.md、理由と出典は docs/organize/rationale.md にある。実装は src/WASo-organize-harness にあり、サブエージェントは変えない。

## 検査

1. `waso_organize_scan(root)` で、強い規則の指摘を読む。root は、WASo-JP のリポジトリーからの相対パスか絶対パスである。
2. 指摘は、規則の ID ごとに修正する。理由は rationale.md の同じ ID の節にある。
3. Edit と Write の後には、書いたファイルとそのディレクトリーの指摘が、ツールの結果に添えて返る。

範囲が W'、N、F の規則（N-4、C-3、C-4、F-3、D-6、A-1）は、WASo-JP のエディターが、メッセージとドキュメントのレビューで判定する。

## 工程と成果物

1. `waso_organize_plan(root)` で、プロジェクトを工程の表に登録する。工程は SRR、PDR、CDR、QR、AR、ORR である。
2. 成果物ごとに `waso_organize_deliverable` で状態を進める。
   - 「作成中」にするときは `path` を、依るファイルがあれば `traces` を指定する。
   - 作らない成果物は、`reason` に除外の理由を書く（P-2）。「除外」にするのは人間で、管理 GUI の「工程」で決定する。除外の成果物はレビューを通る条件を満たすので、エージェントは「除外」にできない。
3. `waso_organize_state(root)` で、現在の工程と成果物の状態を読む。承認の後に成果物か依るファイルが変わると、「要更新」になる（P-4）。修正して「レビュー中」に戻す。

人間は、管理 GUI の「構造」と「工程」のタブで、同じ状態を見て変えられる。
