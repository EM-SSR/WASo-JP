# LED の表示灯のドキュメント

このディレクトリーには、LED の表示灯の成果物のうち、qmd で書くドキュメントを置いている。ファイルの名前は、成果物の記号を小文字にしたものである。changes.qmd だけは、成果物の記号を持たない記録なので、中身を表す英語の名前にした。記録の型の成果物は、版の分け方で置く場所が違う。レビューごとにファイルを分ける記録（ERC）は、名前の後ろにレビューの略語を付け、どの版も docs/ に置く。同じファイルで版を重ねる記録（DOCL と HDR）は、新しい版を作るときに、前の版を records/ に移す。各ファイルの版と状態は、docl.qmd にある。

このファイルで使う略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| LED | 発光ダイオード（Light Emitting Diode） |
| qmd | Quarto で描画する Markdown のファイル（Quarto Markdown） |
| PDR | 基本設計レビュー（Preliminary Design Review） |
| CDR | 詳細設計レビュー（Critical Design Review） |
| CR | 変更の要求（change request） |
| ERC、DRC | 電気的な規則の検査（Electrical Rules Check）、設計規則の検査（Design Rules Check）。ERC は成果物の記号にも使う |
| SYRS、SDP、REVP、VERP、VERR、DOCL、HDR、ARCH、BOM、LAND、FAB、ASM、USRD | 成果物の記号。docs/waiso-auth/pcb/process.md の成果物の表で定めた |

このディレクトリーのファイルは、次のとおりである。

| ファイル | 成果物 |
|---|---|
| syrs.qmd | SYRS：要求仕様 |
| changes.qmd | 承認した成果物への変更の要求と、その承認の記録（識別番号 LED-IND-CR）。成果物の表にない記録なので、成果物の記号を持たない |
| sdp.qmd | SDP：開発の計画 |
| revp.qmd | REVP：レビューの計画 |
| verp.qmd | VERP：検証の計画 |
| verr.qmd | VERR：検証の報告 |
| docl.qmd | DOCL：ドキュメントの一覧と、HDR：各ドキュメントのヘッダーの一覧 |
| arch.qmd | ARCH：システムの構造と参照指定の表 |
| bom.qmd | BOM：部品表 |
| land.qmd | LAND：ランドパターンの選定 |
| erc-pdr.qmd | ERC：ERC と DRC の結果の記録（PDR の版 A） |
| erc-cdr.qmd | ERC：ERC と DRC の結果の記録（CDR の版 B） |
| fab.qmd | FAB：製造の指示と書き出しの計画。製造のデータのファイルは、まだ書き出していない。人間が書き出しを承認した後に、fab/ に書き出す |
| asm.qmd | ASM：組立てと受入れの基準の記録 |
| usrd.qmd | USRD：取扱説明書 |
| records/ | 同じファイルで版を重ねる記録（DOCL と HDR）の前の版 |
