# checks — Docs の 10 個の検査

検査は (ファイル, パラメーター) を受け取り、waiso_auth.checks.finding の形の行に value を加えた列を返す。判定に必要な値がないときは、MissingData を送る。\_\_init\_\_.py が、検査と型 $Y_{\text{Docs}}$ を waiso_auth に登録する。

| ファイル | 検査 | 規則 |
|---|---|---|
| structure.py | docs-items、docs-numbering、docs-placeholder | WI-1、2、3〜9、12 |
| status.py | docs-status | WI-37 |
| sentence.py | docs-sentence、docs-paragraph | WI-17、19、23、30、32 |
| link.py | docs-link | WI-13 |
| terms.py | docs-terms | WI-33 |
| language.py | docs-language | WI-36（判定者は L） |
| readability.py | docs-readability | WI-38（成果物がしきい値を書く規則） |
