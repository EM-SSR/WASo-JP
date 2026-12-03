# docs：部品の良否判定モデルの qmd の成果物

qmd で書いた成果物である。ファイルの名前は、成果物の中身を表す語である。成果物の記号と、出すレビューは、開発の計画（development-plan.qmd）の「工程と成果物」の表にある。ドキュメントの一覧は、document-list.qmd にある。

| 分け方 | ファイル |
|---|---|
| 要求 | system-requirements.qmd、interface-requirements.qmd、software-requirements.qmd |
| 計画 | development-plan.qmd、review-plan.qmd、verification-plan.qmd、validation-plan.qmd、test-plan.qmd |
| 設計 | system-structure.qmd、interface-control.qmd、software-design.qmd |
| AI の成果物 | acquired-knowledge.qmd、data-record.qmd、model-card.qmd、model-evaluation.qmd、risk-management.qmd、impact-assessment.qmd |
| 検証 | validation-specification.qmd、test-report.qmd、coverage-report.qmd、trace-matrix.qmd、verification-report.qmd |
| 使い方と一覧 | user-manual.qmd、document-list.qmd、document-headers.qmd |

重要度の分類の記録（CRIT）は、qmd の成果物であるが、../src/criticality.qmd に置いた。Software の検査は、アダプターの出力のディレクトリーから親へたどって、この記録を探すからである。

## 略語

| 略語 | 元の用語 |
|---|---|
| AI | 人工知能（Artificial Intelligence） |
| qmd | Quarto で描画する Markdown のファイル（Quarto Markdown） |
