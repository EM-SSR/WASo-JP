# checks

PCB の強いルールの検査である。各検査は `(対象のファイル, パラメーター)` を受け取り、指摘の列を返す。\_\_init\_\_.py を読み込むと、下の名前で waiso_auth の検査の登録に足す。kinds の決まりは waiso_auth/checks/README.md にある。

| 名前 | モジュール | 対象 | パラメーター | kind |
|---|---|---|---|---|
| erc | kicad.py | 回路図（.kicad_sch） | exclude：除外する違反の種類と理由 | kicad-cli の違反の種類（例：power_pin_not_driven） |
| drc | kicad.py | 基板（.kicad_pcb） | rules：ネットクラスごとの値、exclude | 同上 |
| conductor | conductor.py | ネットクラスの表 | netclasses：電流、許す温度上昇、銅の厚さ（oz）、層 | parameter |
| refdes | refdes.py | ネットリスト（.net） | classes：IEC 81346-2 のクラスのコードの一覧 | format、duplicate、class |

除外には必ず理由を書く。理由のない除外は、検査が受け付けない。

erc と drc は、設計のディレクトリーの KiCad のファイル（.kicad_pcb、.kicad_sch、.kicad_pro、.kicad_dru、ライブラリーの表）を一時的なディレクトリーに写して実行する。元のファイルは変えない。

- ライブラリーの表が設計にないときは、KiCad に付いてくる標準の表（share/kicad/template）を置く。KiCad を GUI で一度も起動していない端末では、ユーザーの設定に表がなく、標準のライブラリーの記号が lib_symbol_issues と footprint_link_issues になるからである。
- .kicad_pro がないときは、空のプロジェクトを置く。kicad-cli は、同じ名前の .kicad_pro があるときだけ、プロジェクトの表を読む。
- drc の rules の値は、設計者の .kicad_dru の規則の後ろに足す。基板と同じ名前の回路図があれば、回路図との照合の違反（schematic_parity）も出す。
