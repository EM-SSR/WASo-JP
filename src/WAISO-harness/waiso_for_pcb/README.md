# waiso_for_pcb

プリント基板（PCB）のプロファイル $\Pi_{\text{PCB}}$ の Python のパッケージである。waiso_auth を読み込む。式は docs/waiso-auth/pcb/formalization.md にある。

| モジュール | 仕事 |
|---|---|
| \_\_init\_\_.py | PCB の工程の表（docs/waiso-auth/pcb/process.md）のパスと、organize のモデルの名前 waiso |
| checks/ | PCB の検査 $K'_{\text{PCB}}$。読み込むと waiso_auth に登録される。分け方は checks/README.md |
| plugin.py | 管理システムへのつなぎ。init で検査と工程の表を登録する。ツールとビューは持たない |

organize のモデルの名前は、分ける前の WAISO と同じ waiso にした。登録済みのプロジェクトの工程の状態を、そのまま読むためである。
