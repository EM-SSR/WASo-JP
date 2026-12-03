# waiso_for_software

ソフトウェアのプロファイル $\Pi_{\text{SW}}$ の Python のパッケージである。waiso_auth だけを読み込む。式は docs/waiso-auth/software/ の formalization.md と languages.md にある。waiso_for_neuralware は、このパッケージの上に作る（決定 38）。

検査は $K'_{\text{SW}}(\ell, \omega) = \mathrm{judge}_\omega \circ \mathrm{conv}_\ell(\omega) \circ \mathrm{run}_\ell(\omega)$ の形で、二つの段に分かれる。

1. adapters が、言語 $\ell$ のツールを呼び、量 $\omega$ の結果を共通の形式（JUnit XML、LCOV、SARIF 2.1.0）のファイルに書く。
2. checks が、共通の形式のファイルを規則で判定する。checks は言語を引数に持たない。

| パス | 中身 |
|---|---|
| \_\_init\_\_.py | 分野の名前 SW、工程の表のパス |
| formats.py | 共通の形式の読み取りと書き出し |
| components.py | 重要度の分類の記録の読み取り。$\mathrm{files}(x)$、$c(x)$、コンポーネントごとのしきい値 |
| adapters/ | 言語のアダプター。中身は adapters/README.md |
| checks/ | 判定 $\mathrm{judge}_\omega$ と、成果物の型の登録。中身は checks/README.md |
| plugin.py | 管理システムへのつなぎ。工程の表を organize に登録する |

## 共通の形式のファイルを作る

リポジトリーのルートで、次を実行する。出力のディレクトリーは、プロジェクトのルートの下に置く。検査は、出力のファイルから親のディレクトリーへたどって、重要度の分類の記録を探すからである。

```
set PYTHONPATH=src/WAISO-harness;src/WASo-JP-harness;src/WASo-organize-harness
py -3.12 -m waiso_for_software.adapters python プロジェクト プロジェクト/out
```

結果は、量ごとに、書いたファイルのパスか、書けなかった理由（⊥、ツールがない）を 1 行で示す。書けなかった量の規則は、判定の値が情報不足になる。

## 重要度の分類の記録

記録は qmd で、YAML のヘッダーに次の欄を持つ。パスは全て、記録のディレクトリーからの相対パスである。

| 欄 | 値 |
|---|---|
| type | 重要度の分類の記録 |
| sources | $\mathit{Src}(\delta)$ を決めるディレクトリーかファイルの列 |
| components | コンポーネントの列。各要素は id、language、units、c0、c、status と、formalization.md「案と承認の記録」の欄を持つ |
| components[].interferes | $(x, y) \in I$ を満たす $y$ の id の列 |
| components[].thresholds | 出典に値のないしきい値（stmt、dec、mcdc、lint、type、cwe-特性）と、書いた日付 written。complexity_reason を書くと $\theta_{\mathrm{cx}} = 15$ になる |
| components[].justified | 網羅の種類 → 分析で振る舞いを確認した箇所の数 $\lvert J_m(x) \rvert$ |

units の要素は、ディレクトリーかファイルである。ディレクトリーは、その下の言語の拡張子のファイルの全てに写す。CMake のターゲットのように、ディレクトリーで表せない単位は、ファイルを並べる。thresholds の値は、評価の日付（共通の形式のファイルを書いた日）より前に書く。
