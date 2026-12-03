# プロファイル CAD の定式化：工程と成果物

## 範囲

このファイルは、[formalization.md](formalization.md) の節「工程と成果物」の内容である。formalization.md の字数が、構造の規則 F-1 の最大値（14,000 字）を超えたので、この節を formalization-process.md に分割した。

## 工程と成果物

$\Phi_{\text{CAD}}$ は ECSS（欧州宇宙標準化協力機構。European Cooperation for Space Standardization）のレビューの列である（決定 14）。解析の報告書には、FDA 2023 の 9 段の手順を追加する（決定 14）。手順 6 は解析の前に、手順 8 は解析の後に、証拠が十分かを評価する（[cae-standards-evidence](../survey/evidence/cae-standards-evidence.md)）。手順を完了するレビューは、次のとおりである（決定 22）。

- 手順 1〜3：SRR（System Requirements Review）
- 手順 4〜6：PDR（Preliminary Design Review）
- 手順 7〜9：CDR（Critical Design Review）

式の QR、AR、ORR の元の用語は、[docs/waiso/formalization.md](../../waiso/formalization.md) の表にある。

```math
\nu(\delta, k) = \begin{cases}
3 & \text{解析の報告書} \in \mathrm{type}(\delta),\ k = \mathrm{SRR} \\
6 & \text{解析の報告書} \in \mathrm{type}(\delta),\ k = \mathrm{PDR} \\
9 & \text{解析の報告書} \in \mathrm{type}(\delta),\ k \in \{\mathrm{CDR},\ \mathrm{QR},\ \mathrm{AR},\ \mathrm{ORR}\} \\
0 & \text{それ以外}
\end{cases}
```

$\hat\nu(\delta) \ge \nu(\delta, k)$ は、[formalization/review.md](../formalization/review.md)「レビューを通る条件」の $\mathrm{pass}_d$ の項である。

$\Delta_{\text{CAD}}$ の表は、docs/waiso-auth/cad/process.md に置く（決定 24）。$\Delta_{\text{CAD}}$ は、PCB の表と共通の行に、CAD だけの行を追加したものである。CAD だけの行は、次の表のとおりである。

| 記号 | 成果物 | 15289 の型 | 15288 の工程 |
|---|---|---|---|
| MDL、DRW | 3D モデル、2D 図面 | 記述 | 設計の定義 |
| BOM | 部品表 | 仕様 | 設計の定義 |
| MESH、ANA | メッシュと解析の結果、解析の報告書 | 記録、報告 | システムの分析 |
| CHK | 検査の結果の記録 | 記録 | 検証 |
| FAB | 製造に引き渡す STEP のデータ | 仕様 | 実装 |

PCB の表と共通の行の記号は、次のとおりである。各記号が表す成果物は、[pcb/process.md](../pcb/process.md) の表にある。

- 要求と計画：SYRS、SDP、REVP、VERP
- 構造：ARCH
- 検証と受入れ：VERR、ACCP
- 運用と保守：USRD、MNTP
- ドキュメントの管理：DOCL、HDR

ライターは、bootstrap.md のフェーズ 8 で成熟度の値を記載し、レビューを受ける。FAB の出力は $H_{\mathrm{ap}}$ に入る。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-30 | 最初の版。[formalization.md](formalization.md) の節「工程と成果物」を移した |
