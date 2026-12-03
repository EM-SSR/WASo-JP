# waiso_for_cad

機械（CAD、CAE）のプロファイル $\Pi_{\text{CAD}}$ の Python のパッケージである。waiso_auth を読み込む。式は docs/waiso-auth/cad/formalization.md にある。

| モジュール | 仕事 |
|---|---|
| \_\_init\_\_.py | CAD の工程の表（docs/waiso-auth/cad/process.md）のパスと、organize のモデルの名前 waiso-cad |
| steps.py | 解析の報告書の FDA 2023 の手順の項 $\nu(\delta, k)$ と $\hat\nu(\delta)$ |
| checks/ | CAD の検査 $K'_{\text{CAD}}$ と、STEP の型。読み込むと waiso_auth に登録される。分け方は checks/README.md |
| jobs/ | 別のプロセスで走らせるスクリプト。FreeCADCmd の中で走らせる shape_report.py と、ezdxf を入れた uv の環境で走らせる dxf_annotations.py |
| plugin.py | 管理システムへのつなぎ。init で検査と型を登録し、工程の表があれば organize に登録する |

使う外部のツールは、FreeCAD（FreeCADCmd）と NIST の SFA（sfa-cl）である。場所は、環境変数 FREECADCMD と SFA_CLI、PATH、data/tools.json の roots の順に探す。
