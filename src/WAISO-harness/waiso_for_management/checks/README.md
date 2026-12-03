# checks — MG の 13 個の検査

検査は (ファイル, パラメーター) を受け取り、waiso_auth.checks.finding の形の行に value を加えた列を返す。判定に必要な値がないときは、MissingData を送る。\_\_init\_\_.py が、検査と型と拡張子の規則を waiso_auth に登録する。

| ファイル | 検査 |
|---|---|
| network.py | mg-acyclic、mg-logic、mg-critical-path、mg-float |
| load.py | mg-resource-load、mg-vertical-trace |
| wbs.py | mg-wbs-cover、mg-split |
| earned_value.py | mg-evm、mg-jcl |
| documents.py | mg-risk-index、mg-items、mg-gate。どれも YAML の欄を読むだけの短い検査なので、1 個のファイルにまとめた |
