# data

検査と工程のモデルが読む表である。

| ファイル | 中身 |
|---|---|
| phases.tsv | 工程の列 $\Phi$ と成果物 $\Delta$。ECSS-E-ST-40C の付属書 Q の表から作った。`source_line` は docs/sources/standards/process/ecss-2025-e-st-40c-rev1-software.txt の表の行である |
| ignore.txt | 検査から外すパス $X$ |

phases.tsv の1行は、成果物 1 個と、それを最初に出すレビュー $\varphi(\delta)$ である。成果物の無い行は、レビューだけを表す。SRelD は付属書 Q の表に出ないので、表の外に置いた。SMP は、ORR の表の保守計画（5.10.2.1）の行に当てた。
