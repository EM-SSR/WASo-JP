# プロファイル PCB の定式化

このファイルは、waiso-for-pcb が出すプロファイル $\Pi_{\text{PCB}}$ を規定する。記号は [formalization/README.md](../formalization/README.md) の表による。審査の式は [formalization/review.md](../formalization/review.md) にある。

$\Pi_{\text{PCB}}$ は、今の WAISO の検査と工程の表から作る（決定 13）。

| 要素 | 内容 |
|---|---|
| $\mathcal{S}'_{\text{PCB}}$ | 電気技術の 4 本、PCB と組立ての 9 本、JIS の 3 本（[requirements.md](../requirements.md)「規格」） |
| $Y_{\text{PCB}}$ | 回路図、ネットリスト、基板、部品表、製造データ |
| $K'_{\text{PCB}}$ | erc、drc、conductor、refdes。今は src/WAISO-harness/waiso/checks にあり、src/WAISO-harness/waiso_for_pcb に移る |
| $\Phi_{\text{PCB}}$、$\Delta_{\text{PCB}}$ | ECSS のレビューの列（WAISO の決定 1）と、[process.md](process.md) の 18 行。表は、docs/waiso/process.md から移した（決定 24） |
| $\Theta^{0}_{\text{PCB}}$ | ランドパターンは KLC（KiCad Library Conventions）の値（WAISO の決定 2）、導体は IPC-2221 と IPC-2152 の表と式 |
| $H_{\mathrm{ap}}$ | 製造のデータの出力 |

KiCad は D:\Programs\KiCAD にある（決定 23）。検査の証拠の tool と version には、D:\Programs\KiCAD の KiCad の名前と版を書く。
