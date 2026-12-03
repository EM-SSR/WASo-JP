# MG の工程と成果物の表

## 範囲

このファイルは、プロファイル MG の成果物の表 $\Delta_{\text{MG}}$ と、各レビューで求める成熟度 $\mu^{*}(\delta, k)$ を規定する（[formalization.md](formalization.md)「成果物と成熟度」）。WASo-JP harness の管理システムは、この表を参照し、工程のモデル waiso-management に登録する（仮説）。読み手は、成果物を作成するエージェントと、工程を実行する人間である。

表の形は、Software の表（[software/process.md](../software/process.md)）と Docs の表（[documentation/process.md](../documentation/process.md)）と同じである。ただし、レビューの列は、$\Phi_{13}$ の 13 列である（formalization.md「工程の列」）。成果物の表は 13 行からなる。PCB、CAD、Software の表に共通の 11 行は、MG の表に追加しない。理由は、節「共通の行」にある。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization.md](formalization.md) | $\Phi_{13}$、成果物の型と $g(y)$、表 F-1 から成熟度を決定する式 |
| [design.md](design.md) | 表を登録する関数と、型の YAML の欄 |
| [software/process.md](../software/process.md)、[documentation/process.md](../documentation/process.md) | 表の形、成熟度、根拠の水準 |
| [decisions/docs-management-math.md](../decisions/docs-management-math.md) | 決定 55、56 |
| [ECSS-M-ST-10C Rev.1](../../sources/standards/management/planning/ecss-2009-m-st-10c-rev1-project-planning.txt) | 4.4.3 のレビューの目的、表 F-1、附属書 F |
| [ECSS-M-ST-10-01C](../../sources/standards/management/planning/ecss-2008-m-st-10-01c-reviews.txt) | 箇条 1 の範囲と、5.5.6 のレビューの決定 |
| [15288 の目次](../../sources/standards/process/iso-iec-ieee/iso-iec-ieee-2023-15288-system-life-cycle-contents.md)、[15289 の目次](../../sources/standards/process/iso-iec-ieee/iso-iec-ieee-2019-15289-information-items-contents.md) | 工程の番号と、情報項目の番号 |

## 略語

略語の元の用語は、formalization.md「略語」と、formalization.md が引く略語の表にある。表の「記号」の列の値は、成果物の記号である。記号の元の名前は、同じ行の「成果物」の列にある。

## 表の読み方

### 列

表の 1 行は、情報項目 1 個に該当する。「15289 の型」の列は、ISO/IEC/IEEE 15289 の汎用の型である。値は、formalization.md「成果物の形式と型」の $g(y)$ と同じである。「15288 の工程」の列は、その成果物を作成する ISO/IEC/IEEE 15288 の工程である。MDR から MCR までの 13 列は、そのレビューで求める成熟度である。

- 「なし」は、そのレビューで新しい成熟度を求めないことを表す。
- 空の欄は、原文で値が決定されない欄である。空の欄の理由は、節「レビューと成熟度を選択した理由」にある。

管理システムは、前のレビューで求めた成熟度を、後のレビューにも引き継ぐ。waiso_auth/process.py の model は、空の欄を「なし」と同じに参照する。そのため、空の欄のレビューでは、前のレビューで求めた成熟度を引き継ぐ。

### レビュー

13 個のレビューは、ECSS-M-ST-10C の 4.4.3 が挙げるレビューである（決定 55）。段階と目的は、4.4.3 の本文による。日本語の名前は、[profiles/generalization-docs-management-math.md](../profiles/generalization-docs-management-math.md) の略語の表の名前を元にした。CRR の名前は、4.4.3.7.5 の commissioning に合わせて、「試運転の結果のレビュー」にした。次の 7 個のレビューの名前は、仮説である。

- Phase 0 と A の MDR、PRR
- Phase E の FRR、LRR、CRR、ELR
- Phase F の MCR

| 略語 | 名前 | 段階 | 主な目的（ECSS-M-ST-10C の箇条） |
|---|---|---|---|
| MDR | ミッション定義レビュー | 0 | ミッションの記述を出力し、予備の技術要求仕様と計画の面を評価する（4.4.3.2.4） |
| PRR | 予備要求レビュー | A | 管理、エンジニアリング、製品保証の予備の計画を出力する。Phase B に進めるシステムと運用の構想を選択する（4.4.3.3.4） |
| SRR | システム要求レビュー | B | 更新した技術要求仕様を出力する。予備の設計と、予備の検証の計画を評価する（4.4.3.4.3） |
| PDR | 基本設計レビュー | B | 管理、エンジニアリング、製品保証の最終の計画を出力する。製品の木、WBS、仕様の木を出力する（4.4.3.4.4） |
| CDR | 詳細設計レビュー | C | 最終の設計と、組立て、結合、試験の計画を出力する（4.4.3.5.3） |
| QR | 適格性確認レビュー | D | 設計が要求を満たすことを、検証の工程が示したかを確認する（4.4.3.6.3） |
| AR | 受入れレビュー | D | 製品の引き渡しを認める（4.4.3.6.4） |
| ORR | 運用準備レビュー | D | 運用の手順と、運用のチームの準備を確認する（4.4.3.6.5） |
| FRR | 飛行準備レビュー | E | 打ち上げの前に、飛行と地上のセグメントの準備を確認する（4.4.3.7.3） |
| LRR | 打ち上げ準備レビュー | E | 打ち上げの直前に、打ち上げの準備ができたことを宣言する（4.4.3.7.4） |
| CRR | 試運転の結果のレビュー | E | 軌道上の試運転を終え、通常の運用の準備ができたことを宣言する（4.4.3.7.5） |
| ELR | 運用終了レビュー | E | ミッションが運用を完了したことを確認する（4.4.3.7.6） |
| MCR | ミッション終了レビュー | F | 廃棄の活動を全て完了したことを確認する（4.4.3.8.3） |

打ち上げのない計画では、FRR と LRR を開かない。その計画での成熟度の扱いは、formalization.md「打ち上げのないとき」と、design.md「テーラリングの表」による。

### 成熟度

成熟度の値と意味は、software/process.md「成熟度」と同じである。REVD の行は、15289 の型が記録である。この表では、software/process.md「成熟度」と同じく、記録の行の値を Baseline と「なし」だけで記載する。

ECSS-M-ST-10C の表 F-1 にある行の値は、formalization.md「表 F-1 から成熟度を決定する式」で決定する。式の 1 行目は、最後の印のレビューで Final にする行である。この行は、附属書 F の本文による。2〜4 行目は仮説である。そのため、4.4.3 の本文がレビューでの版の段階を規定するときは、本文の値を使用する。本文の値と式の値が違う行は、SCH である。

### 表 F-1 の印の確認

表 F-1 の印の列は、PDF のテキストでは崩れていた。そこで、pdftotext の -table の出力で、印のレビューを確認した。formalization.md は、SCH と RAR に付けた FRR の印を仮説とした。この出力では、二つの印は FRR の列にある。

### 根拠の水準

「根拠」の列は、「規格 箇条（水準）」の形で記載する。水準の 3 値と意味は、software/process.md「根拠の水準」と同じである。この表で本文の水準の資料は、次のとおりである。

- ECSS-M-ST-10C Rev.1（4.4.3、表 F-1、表 G-1、附属書 A〜D、F）
- ECSS-M-ST-10-01C（1、5.5.6、5.6）
- ECSS-M-ST-60C（附属書 B、C、G、J）と ECSS-M-ST-80C（附属書 A〜C）。表 F-1 と表 G-1 の DRD の列が、各行の附属書を示す
- ISO/IEC/IEEE 24748-1:2024（表 1、A.9.3）
- NASA NPR 7120.5F（2.4.4.3）

無料の水準の資料は、次のとおりである。

- ISO/IEC/IEEE 15288、15289、29148 の目次
- ISO/IEC/IEEE 24748-4、16326 と ISO 55001 の試し読みの目次

15289 の箇条 8.3 は、15288 の工程を情報項目に対応付ける。箇条 8.3 の内容はまだ参照していない。そのため、成果物の表のうち、SAMP 以外の行は「ISO/IEC/IEEE 15289 8.3（知識）」を根拠に含む。SAMP の行は、15288 の工程を空にしたので、8.3 を根拠に含まない。

## 共通の行

PCB、CAD、Software の表に共通の 11 行は、MG の表に追加しない。11 行の記号は、次のとおりである。

- 要求と計画：SYRS、SDP、REVP、VERP
- 構造：ARCH
- 検証、受入れ、運用、保守：VERR、ACCP、USRD、MNTP
- 情報管理：DOCL、HDR

入れない理由は、次の 2 個である。

- formalization.md の $\Delta_{\text{MG}}$ は、表 F-1 の管理のドキュメントと、ConOps、SEMP、SAMP、REVD からなる。$\Delta_{\text{MG}}$ は、共通の 11 行を含まない。
- 共通の 11 行は、$\Phi_6$ の 6 列で値を有する。MG の 13 列のうち、$\Phi_6$ にない 7 列の値は、共通の行の表にない。7 列は、節「レビュー」で名前を仮説とした 7 個のレビューの列である。

## 成果物の表

| 記号 | 成果物 | 15289 の型 | 15288 の工程 | MDR | PRR | SRR | PDR | CDR | QR | AR | ORR | FRR | LRR | CRR | ELR | MCR | 根拠 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CONOPS | 運用構想書（ConOps） | 記述 | ビジネス又はミッションの分析 |  | Baseline |  |  | なし | なし | なし | なし | なし | なし | なし | なし | なし | ECSS-M-ST-10C 4.4.3.2.2（本文）、ECSS-M-ST-10C 4.4.3.3.2（本文）、ECSS-M-ST-10C 4.4.3.3.4（本文）、ECSS-M-ST-10C 4.4.3.4.1（本文）、ISO/IEC/IEEE 29148 附属書 B（無料）、ISO/IEC/IEEE 15289 10.8（無料）、ISO/IEC/IEEE 15288 6.4.1（無料）、ISO/IEC/IEEE 15289 8.3（知識） |
| SEMP | システムズエンジニアリングの管理の計画（SEMP） | 計画 | プロジェクトの計画 | なし | Preliminary |  | Final | なし | なし | なし | なし | なし | なし | なし | なし | なし | ECSS-M-ST-10C 4.4.3.3.2（本文）、ECSS-M-ST-10C 4.4.3.3.4（本文）、ECSS-M-ST-10C 4.4.3.4.1（本文）、ECSS-M-ST-10C 4.4.3.4.4（本文）、ISO/IEC/IEEE 24748-4 6（無料）、ISO/IEC/IEEE 15288 6.3.1（無料）、ISO/IEC/IEEE 15289 8.3（知識） |
| PMP | プロジェクトの管理の計画（PMP） | 計画 | プロジェクトの計画 | なし | Preliminary | Baseline | Final | なし | なし | なし | なし | なし | なし | なし | なし | なし | ECSS-M-ST-10C 表 F-1（本文）、ECSS-M-ST-10C 附属書 A（本文）、ECSS-M-ST-10C 附属書 F（本文）、ECSS-M-ST-10C 4.4.3.3.4（本文）、ECSS-M-ST-10C 4.4.3.4.4（本文）、ISO/IEC/IEEE 16326 7（無料）、ISO/IEC/IEEE 15289 10.42（無料）、ISO/IEC/IEEE 15288 6.3.1（無料）、ISO/IEC/IEEE 15289 8.3（知識） |
| PT | 製品の木 | 記述 | プロジェクトの計画 | なし | Preliminary | Baseline | Updated | Updated | Updated | Final | なし | なし | なし | なし | なし | なし | ECSS-M-ST-10C 表 F-1（本文）、ECSS-M-ST-10C 附属書 B（本文）、ECSS-M-ST-10C 附属書 F（本文）、ECSS-M-ST-10C 4.4.3.4.4（本文）、ISO/IEC/IEEE 15288 6.3.1（無料）、ISO/IEC/IEEE 15289 8.3（知識） |
| WBS | 作業分解構成（WBS） | 記述 | プロジェクトの計画 | なし | Preliminary | Baseline | Final | なし | なし | なし | なし | なし | なし | なし | なし | なし | ECSS-M-ST-10C 表 F-1（本文）、ECSS-M-ST-10C 附属書 C（本文）、ECSS-M-ST-10C 附属書 F（本文）、ECSS-M-ST-10C 4.4.3.4.1（本文）、ECSS-M-ST-10C 4.4.3.4.4（本文）、ISO/IEC/IEEE 15288 6.3.1（無料）、ISO/IEC/IEEE 15289 8.3（知識） |
| WPD | 作業パッケージの記述（WPD） | 記述 | プロジェクトの計画 | なし | Preliminary | Baseline | Final | なし | なし | なし | なし | なし | なし | なし | なし | なし | ECSS-M-ST-10C 表 F-1（本文）、ECSS-M-ST-10C 附属書 D（本文）、ECSS-M-ST-10C 附属書 F（本文）、ISO/IEC/IEEE 15288 6.3.1（無料）、ISO/IEC/IEEE 15289 8.3（知識） |
| SCH | 日程 | 計画 | プロジェクトの計画 | Preliminary | Preliminary |  | Baseline | Updated | Updated | Updated | Updated | Final | なし | なし | なし | なし | ECSS-M-ST-10C 表 F-1（本文）、ECSS-M-ST-10C 附属書 F（本文）、ECSS-M-ST-10C 4.4.3.4.1（本文）、ECSS-M-ST-10C 4.4.3.4.2（本文）、ECSS-M-ST-60C 附属書 B（本文）、ISO/IEC/IEEE 15288 6.3.1（無料）、ISO/IEC/IEEE 15289 8.3（知識） |
| CER | コストの見積りの報告 | 報告 | プロジェクトの計画 | なし | Preliminary | Baseline | Final | なし | なし | なし | なし | なし | なし | なし | なし | なし | ECSS-M-ST-10C 表 F-1（本文）、ECSS-M-ST-10C 附属書 F（本文）、ECSS-M-ST-10C 4.4.3.4.1（本文）、ECSS-M-ST-60C 附属書 G（本文）、ISO/IEC/IEEE 15288 6.3.1（無料）、ISO/IEC/IEEE 15289 8.3（知識） |
| RPOL | リスク管理の方針 | 方針 | リスク管理 | Preliminary | Baseline | Updated | Final | なし | なし | なし | なし | なし | なし | なし | なし | なし | ECSS-M-ST-10C 表 F-1（本文）、ECSS-M-ST-10C 附属書 F（本文）、ECSS-M-ST-80C 附属書 A（本文）、ISO/IEC/IEEE 15288 6.3.4（無料）、ISO/IEC/IEEE 15289 8.3（知識） |
| RMP | リスク管理の計画 | 計画 | リスク管理 | Preliminary | Baseline | Updated | Final | なし | なし | なし | なし | なし | なし | なし | なし | なし | ECSS-M-ST-10C 表 F-1（本文）、ECSS-M-ST-10C 附属書 F（本文）、ECSS-M-ST-80C 附属書 B（本文）、ISO/IEC/IEEE 15289 10.52（無料）、ISO/IEC/IEEE 15288 6.3.4（無料）、ISO/IEC/IEEE 15289 8.3（知識） |
| RAR | リスク評価の報告 | 報告 | リスク管理 | なし | Preliminary | Baseline | Updated | Updated | Updated | Updated | Updated | Final | なし | なし | なし | なし | ECSS-M-ST-10C 表 F-1（本文）、ECSS-M-ST-10C 附属書 F（本文）、ECSS-M-ST-10C 4.4.3.4.1（本文）、ECSS-M-ST-10C 4.4.3.5.1（本文）、ECSS-M-ST-80C 附属書 C（本文）、ISO/IEC/IEEE 15288 6.3.4（無料）、ISO/IEC/IEEE 15289 8.3（知識） |
| SAMP | 戦略的なアセット管理の計画（SAMP） | 計画 |  | なし |  |  | なし | なし | なし | なし |  | なし | なし | なし |  | なし | ISO 55001 6.2.1（無料） |
| REVD | レビューの決定の記録 | 記録 | 意思決定の管理 | Baseline | Baseline | Baseline | Baseline | Baseline | Baseline | Baseline | Baseline | Baseline | Baseline | Baseline | Baseline | Baseline | ECSS-M-ST-10-01C 1（本文）、ECSS-M-ST-10-01C 5.5.6（本文）、ECSS-M-ST-10-01C 5.6（本文）、ISO/IEC/IEEE 24748-1 表 1（本文）、NASA NPR 7120.5F 2.4.4.3（本文）、ISO/IEC/IEEE 15289 9.2（無料）、ISO/IEC/IEEE 15288 6.3.3（無料）、ISO/IEC/IEEE 15289 8.3（知識） |

## レビューと成熟度を選択した理由

ECSS-M-ST-10C の附属書 F には注記がある。注記によると、各レビューに提出するデータパッケージの内容は、全て供給者と顧客の契約（business agreement）で決定する。そのため、表 F-1 と 4.4.3 が版の段階を規定しない欄は、契約で決定される欄である。この表では、その欄を空にした。

| 記号 | 選択した理由 | 確認する点 |
|---|---|---|
| CONOPS | Phase A の作業は、システムと運用の構想を作成することを含む（4.4.3.3.2）。PRR は、Phase B に進める運用の構想を選択する（4.4.3.3.4）。選択した構想は PRR で固定するので、PRR で Baseline にした。Phase 0 の作業は、ミッションの構想を挙げ、運用の構想を挙げない（4.4.3.2.2）。そのため、MDR の欄は空にした。Phase B の作業は、運用の構想に対する技術的な解を確認することを含む（4.4.3.4.1）。しかし、SRR と PDR の目的の箇条（4.4.3.4.3、4.4.3.4.4）は、運用の構想の版を挙げない。そのため、SRR と PDR の欄は空にした。formalization.md の MDR、SRR、PDR の値は知識で決定した値なので、この表では使用しない | 15289 の 10.8 と 29148 の附属書 B の本文に、版の段階を決定する記述があるか |
| SEMP | 4.4.3.3.2 によると、供給者は Phase A で SEMP の予備の版を作成する。PRR は、エンジニアリングの予備の計画を出力する（4.4.3.3.4）。PDR は、最終の計画を出力する（4.4.3.4.4）。そのため、PRR で Preliminary に、PDR で Final にした。表 F-1 は、計画のうち PMP にだけ SRR の印を付ける。4.4.3.4.3 の SRR の目的は、計画を挙げない。そのため、SRR の欄は空にした。10C は、SEMP を「system engineering plan」の名前で記載する。この表では、二つを同じ成果物とする（仮説） | 24748-4 の 5.10 の本文が、版の段階を規定するか |
| PMP | 表 F-1 の印は、PRR、SRR、PDR である。値は formalization.md の式で決定した。PRR の Preliminary と PDR の Final は、4.4.3.3.4 と 4.4.3.4.4 の本文とも合う。SRR の Baseline は、式の 3 行目による値である（仮説） | なし |
| PT | 表 F-1 の印は、PRR から AR までの 6 回である。値は formalization.md の式で決定した。4.4.3.4.1 は、Phase B で製品の木を仕上げる（finalize）とする。しかし、表 F-1 は、AR まで印を付ける。附属書 F によると、ドキュメントは最後の印のレビューで完成する。そのため、この表では、PT を AR で Final にした | PDR で出力する製品の木を Final にするか |
| WBS | 表 F-1 の印は、PRR、SRR、PDR である。値は formalization.md の式で決定した。4.4.3.4.1 によると、WBS は Phase B で仕上げる。4.4.3.4.4 によると、PDR で WBS を出力する。PDR の Final は、この本文とも合う | なし |
| WPD | 表 F-1 の印は、PRR、SRR、PDR である。値は formalization.md の式で決定した | なし |
| SCH | 表 F-1 の印は、MDR から FRR までの 9 回である。formalization.md の式は、PRR で Baseline にする。しかし、4.4.3.4.1 は、基準の日程（baseline master schedule）を Phase B で作成するとする。Phase B のレビューは、SRR と PDR である（4.4.3.4.2）。PRR は Phase B の前なので、PRR の値を Preliminary にした。PDR は Phase B の最後のレビューなので、PDR で Baseline にした。SRR は、Phase B の途中のレビューである。基準の日程を SRR の前に作成するかどうかは、本文で決定されない。そのため、SRR の欄は空にした。管理システムは、SRR で PRR の Preliminary を引き継ぐ。CDR から ORR までの Updated と、FRR の Final は、式の値である | 基準の日程を SRR で固定するか。formalization.md の SCH の値を、この表に合わせて修正するか |
| CER | 表 F-1 の印は、PRR、SRR、PDR である。値は formalization.md の式で決定した。4.4.3.4.1 は、Phase B で完成時のコストの基準を作成するとする。SRR は Phase B のレビューなので、SRR の Baseline は、この本文とも合う | なし |
| RPOL、RMP | 表 F-1 の印は、MDR、PRR、SRR、PDR である。値は formalization.md の式で決定した | 80C の本文が、方針と計画の版の段階を規定するか |
| RAR | 表 F-1 の印は、PRR から FRR までの 8 回である。値は formalization.md の式で決定した。4.4.3.4.1 と 4.4.3.5.1 は、Phase B と Phase C でリスクの評価を更新するとする。PDR と CDR の Updated は、この本文とも合う | なし |
| SAMP | 55001 は、試し読みの目次で、6.2.1 の題名だけを確認した。参照した原文は、SAMP を ECSS のレビューに対応付けない。formalization.md の値（PRR で Preliminary、SRR で Baseline、ORR で Updated、ELR で Final）は、知識で決定した値である。そのため、この 4 列の欄を空にした。ほかの列は、formalization.md と同じく「なし」である。15288 の目次には、アセットの管理の工程がない。そのため、「15288 の工程」の欄も空にした。全ての値が空か「なし」なので、管理システムは SAMP の行を工程のモデルに登録しない | 55001 の 6.2.1 の本文が、SAMP を見直す時期を規定するか |
| REVD | 10-01C は、ECSS の管理の規格が挙げる全てのプロジェクトのレビューに適用される（箇条 1）。各レビューでは、審査機関（review authority）が会議を開き、推奨と決定をまとめた報告を出力する（5.5.6b）。そのため、13 回の全てのレビューで、新しい版の記録を作成する。24748-1 の表 1 は、決定の選択肢を挙げる。この記録は、レビューで行う決定の記録なので、15288 の工程を意思決定の管理にした | なし |

## レビューに出さない成果物

次の 4 行は、formalization.md「レビューに出さない成果物」の成果物である。どのレビューでも成熟度を求めないので、成果物の表に追加しない。表 G-1 は、レビューのデータパッケージに入らない管理のドキュメントの表である（ECSS-M-ST-10C 附属書 G）。

| 記号 | 成果物 | 15289 の型 | 15288 の工程 | 根拠 |
|---|---|---|---|---|
| PRG | 日程の進捗の報告 | 報告 | プロジェクトの評価と制御 | ECSS-M-ST-10C 表 G-1（本文）、ECSS-M-ST-60C 附属書 C（本文）、ISO/IEC/IEEE 15289 10.41（無料）、ISO/IEC/IEEE 15288 6.3.2（無料） |
| CMR | コストと工数の報告 | 報告 | プロジェクトの評価と制御 | ECSS-M-ST-10C 表 G-1（本文）、ECSS-M-ST-60C 附属書 J（本文）、ISO/IEC/IEEE 15288 6.3.2（無料） |
| ROAD | プログラムのロードマップ | 計画 |  | ISO 21503（知識） |
| TPL | タスクの計画 | 計画 | プロジェクトの計画 | 決定 56、ISO/IEC/IEEE 24748-1 A.9.3（本文）、ISO/IEC/IEEE 15288 6.3.1（無料） |

15288 の目次には、プログラムの管理の工程がない。そのため、ROAD の「15288 の工程」の欄は空にした。

## 確認する点

- この表は、13 個のレビューの列を有する。waiso_auth/process.py の関数 rows が参照する表は、見出しにレビューの列が 6 個ある表だけである。管理システムがこの表を参照するには、[共通の部分の設計](../profiles/bootstrap-docs-management-math-design.md)が register に追加する引数 reviews が必要である。
- CONOPS、SEMP、SCH、SAMP の値は、formalization.md「成果物の表」の値と違う。formalization.md を、この表に合わせて修正するか。
- design.md「既にあるコードとの接続」の「このファイルは、まだない」の文は、このファイルを記載した後には事実と合わない。design.md の文を修正する必要がある。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
