# waiso_auth

分野によらない審査の Python のパッケージである。waiso だけを読み込む。式は docs/waiso-auth/formalization/ にある。

| モジュール | 仕事 |
|---|---|
| \_\_init\_\_.py | パス |
| rules.py | 規則の状態 $\sigma_q$（Σ の waiso_rules）と扱い $\mathrm{act}(q)$、エディターに渡す節 |
| verify.py | 成果物を審査し、所見（規則の出典、判定の値 $z$、分類 $\chi$、扱い、証拠）を Σ の waiso_findings に書く。判定者が H の規則の、人間の決定も持つ |
| review.py | 分類 $\chi$、件数 $n_q$ での格上げ、扱い $\mathrm{act}$、提出の条件 $\mathrm{submit}$ |
| artifact.py | 成果物の型 $\mathrm{type}(\delta)$ と分野 $d(\delta)$。型は拡張子と qmd の YAML の type で、分野は qmd の YAML の domain か型の分野で決める。拡張子と型の分野はプロファイルが足す |
| views.py | 管理 GUI の「プロファイル」と「依存の木」の値 |
| ops.py | 取り消せない操作の承認の依頼と、人間の決定（WAISO の決定 11） |
| process.py | プロファイルの成果物の表を organize に登録し、$\mathrm{pass}_d(k)$ を求める |
| tools.py | 外部のツールの実行ファイルを探す |
| checks/ | 検査の登録と、分野によらない検査 $K_0$。分け方は checks/README.md |
| plugin.py | 管理システムへのつなぎ。ツール waiso_rules、waiso_check、waiso_request と、「規則」「承認リクエスト」のビュー |
