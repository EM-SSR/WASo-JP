# 規格の和訳の単位と用語集：出典の記録

[translation-terms.md](translation-terms.md) に記載した数値と主張の出典である。

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| WMT 2021 の言語の組と分野 | [WMT 2021](https://aclanthology.org/2021.wmt-1.69) | 要旨、2 節 | 英→仏、中、露、韓、チェコ→独。医療（COVID-19） |
| WMT 2021 の用語集は各言語で約 600 語 | 同上 | 2.1 節、653 ページ | 「providing translations for about 600 terms in each language」 |
| WMT 2021 の提出は 9 チームの 43 件 | 同上 | 3 節、656 ページ | 「We received a total of 43 submissions from 9 teams.」 |
| 英→仏の完全一致率の最高は 0.974 | 同上 | 表 2、659 ページ | ProMT.soft、0.974 |
| 狭い用語集が向く | 同上 | 4.2 節、658 ページ | 「narrow terminology with unambiguous translations is more suitable」 |
| WMT 2023 の言語の組と提出の数 | [WMT 2023](https://aclanthology.org/2023.wmt-1.54) | 要旨 | 中→英、英→チェコ、独→英。7 チームの 21 件 |
| Base、Proper、Random の三つの条件 | 同上 | 2 節、664 ページ | 「we ask the participants to carry out the translation in three distinct modes」 |
| 多くのシステムで用語の正解率は 60〜70 % | 同上 | 5.2 節、667 ページ | 「most systems translate 60%-70% of terminologies correctly」 |
| ChrF と COMET は Proper でも Random でも上がった | 同上 | 5.3 節、表 7、667〜668 ページ | 「both ChrF and COMET improves across all metrics when given any of the two dictionaries」（OPUS-CAT を除く） |
| 一貫性は 10 のうち 9 で Proper により上がり、9 で Random により下がった | 同上 | 表 7、668 ページ | Proper で負は Huawei（−0.010）だけ。Random で正は Huawei（0.042）だけ |
| 一貫性は 0〜1 の F1 で測定する | 同上 | 5 節、666 ページ | 「by means of F1 score on a scale of 0 (no consistent terminology) to 1」 |
| WMT 2025 の二つのトラックと提出の数 | [WMT 2025](https://aclanthology.org/2025.wmt-1.30) | 要旨 | 13 チームの 20 システム（Track 1）、4 チーム（Track 2） |
| 文ごとの用語集は通常 1〜2 項目、ドキュメントごとは最大 1,000 項目 | 同上 | 2.1 節、555 ページ | 「usually 1-2 entries」「up to 1K entries」 |
| 文の単位の上位は 97 % 超 | 同上 | 6.2 節、562 ページ | 「very high terminology accuracy of above 97%」 |
| ドキュメントの単位では 70〜80 % | 同上 | 6.2 節、562 ページ | 「accuracy scores drop to the 70–80% range」 |
| 二つのトラックでは、分野と言語の組も違う | WMT 2025 | 6.2 節、562 ページ | 「we note that the domain and translation direction also changed」 |
| Proper の一貫性は 0.81〜0.92 | 同上 | 6.3 節、563 ページ | 「ranging from 0.81 to 0.92」 |
| DiPMT のプロンプトの形 | [DiPMT](https://arxiv.org/abs/2302.07856) | 2 節、図 1 | 「In this context, the word X means A; the word Y means B,C,D.」 |
| 上位 500 語には候補を追加せず、候補は 3 個まで | 同上 | 3.4 節、4 ページ | 「We do not provide any hints for the 500 most frequent source words」 |
| モデルは OPT-175B と BLOOM-176B | 同上 | 3.1 節 | OPT-175B、Bloom-176B |
| 分野外の BLEU（Bilingual Evaluation Understudy）の平均は 28.16 から 37.56 | 同上 | 表 4、5 ページ | Baseline 28.16、DIPMT 37.56（Bloom） |
| 候補が現れた率は 64.4 % から 75.7 % | 同上 | 表 7、9 ページ | Cat-Eng、Dictionary Hint、64.4 → 75.7（OPT） |
| 参照訳に合う候補だけで 94.2 % | 同上 | 表 7、9 ページ | Cat-Eng、Gold Hint、94.2 |
| Moslem らのモデルは GPT-3.5 text-davinci-003 | [Moslem ら 2023](https://arxiv.org/abs/2301.13294) | 2 節、2 ページ | 「we use GPT-3.5 text-davinci-003 model via its official API」 |
| 用語集の語は最大 5 語 | 同上 | 表 7、6 ページ | 「without and with (maximum 5) glossary terms」 |
| 用語の使用率と品質 | 同上 | 表 7、6 ページ | EN-AR 0.67 → 0.94、2.80 → 3.19。EN-ES 0.87 → 0.96、3.76 → 3.93。EN-FR 0.89 → 0.97、3.55 → 3.64 |
| 用語の強制で文法の正確さが下がる場合がある | 同上 | 7 節、6 ページ | 「sometimes it was detrimental to grammatical accuracy」 |
| 5 語と 10 語で大きな差はない | 同上 | 7 節、6 ページ | 「which does not show a huge difference in performance」 |
| 表 3〜表 7 にない形は規定に使用しない | [Directives Part 2:2021](../../sources/standards/document-structure/iso-iec-2021-directives-part2-cta.txt) | 7.1 | 「verbal forms that are not defined in Table 3 to Table 7 shall not be used」 |
| must を shall の代わりに使用しない | 同上 | 7.2 | 「Do not use "must" as an alternative for "shall".」 |
| may は許可、can は能力か可能性 | 同上 | 7.4 | 「"May" signifies a permission expressed by the document」 |
| 否定の許容を使用しない | 同上 | 7.4、変更の一覧 | 「Negative permissions are ambiguous and should not be used.」 |
| must は外部の制約 | 同上 | 7.6、表 7 | 「External constraints are not requirements of the document.」 |
| JIS（日本産業規格）Z 8301:2019 は Directives Part 2（2018）を考慮した | [JIS Z 8301:2019 のプレビュー](../../sources/standards/document-structure/jsa-2019-jis-z-8301-preview.txt) | 1 適用範囲、注記 2 | 「2018 年に第 8 版として発行された ISO/IEC Directives, Part 2 を考慮して作成した」 |
| 要求は「…でなければならない」「…とする」 | [JIS 原案作成のための手引 第 24 版](https://webdesk.jsa.or.jp/pdf/dev/md_6650.pdf) | 表 1 の 16、4 ページ | 「…である。→ …でなければならない。 …とする。」 |
| 要求に動詞の終止形を加えた | 同上 | 資料 7、117 ページ | 「“…を行う。”及び“…を試験する。”を追加した」 |
| 推奨の形と、文末の「すべきである」を使用しないこと | [JSA の改正の説明会資料（2018）](https://webdesk.jsa.or.jp/pdf/dev/md_4076.pdf) | 2.6、9 ページ | 「…することが望ましい。・・・するのがよい。・・・することを推奨する。」 |
| 許容の形と、「できる」を使用しないこと | 同上 | 2.7、10 ページ | 「“・・（し）てもよい。”、 “・・（し）てよい。” “・・・差し支えない”」 |
| 可能性・能力の形と、文末の「できる」を使用しないこと | 同上 | 2.8、11 ページ | 「“・・・可能性がある”、“・・・場合がある”、“・・・ことがある” “・・・可能である”、“・・・能力がある”」 |
| 外部の制約の形 | JIS 原案作成のための手引 第 24 版 | 資料 7、117 ページ | 「“…に従わなければならないとされている”など」 |
| 適用範囲に「適用できる」と記載しない | 同上 | 資料 7、117 ページ | 「“この規格は、…に適用できる。”という表現形式は使用せず」 |
| 言語の版は技術的に同等で、構成が同一 | Directives Part 2:2021 | 8.1 | 「technically equivalent and structurally identical」 |
| IDT は適用範囲、規定項目、技術的内容、構成の一致 | JIS 原案作成のための手引 第 24 版 | 4 の注 2）、9 ページ | 「技術的内容及び構成（規定要素、箇条番号など）が一致している」 |
| 直訳を避けたかを確認する | 同上 | 表 1 の 14、3 ページ | 「直訳を避け、意訳を心掛けているか」 |
| 意訳と細別への分割は IDT | 同上 | 8.9、34 ページ | 「国際規格を意訳することは、IDT として認められるのか。」に「IDT として認められる。」 |
| 注記の要求事項は本文に移し、IDT のまま | 同上 | 8.9、34 ページ | 「必ず本文に規定する。また、IDT として問題ない。」 |
| Footnote は「注」、Foreword は訳さない | 同上 | 表 8 の注 a）b）、14 ページ | 「JIS として不要な“Foreword”は、翻訳して付ける必要はない。」 |
| Introduction の内容は、必要なら解説に記載する | JIS 原案作成のための手引 第 24 版 | 8.9、34 ページ | 「JIS の序文には記載せず、必要に応じて解説に記載するのがよい。」 |
| 明らかな誤りを修正し、注記に理由を記載する | 同上 | 8.8 c）、34 ページ | 例 8、例 9 |
| 構成の語の訳 | 同上 | 表 8、14 ページ | Clause 箇条、Note(s) 注記、Note to entry 注釈、Footnote 注 |
| 要素ごとに置ける規定の種類 | [JSA の記載可・不可の表（2018）](https://webdesk.jsa.or.jp/pdf/dev/md_4077.pdf) | 1〜2 ページ、「Z 8301 改正」の行 | まえがき、適用範囲、注記、本文の注、例は要求、推奨、許容が × |
| 注記は要求を含まない | Directives Part 2:2021 | 24.5 | 「Notes shall not contain requirements」 |
| 図と表の注（footnote）は要求を含んでよい | 同上 | 28.5.5、29.5.2 | 「Footnotes to tables may contain requirements.」 |
| 用語の種類は優先、許容、非推奨 | 同上 | 16.5.5 | Preferred terms、Admitted terms、Deprecated terms |
| 注釈は用語の使い方の規定を含んでよい | 同上 | 16.5.9 | 「provisions (statements, instructions, recommendations or requirements) relating to the use of a term」 |
| JIS は「代替用語：」「推奨しない用語：」と記載する | JSA の改正の説明会資料（2018） | 2.4、7 ページ | 「“代替用語：”、“推奨しない用語：”と表記し、優先用語と区別する」 |
| IEV は約 80 の部、約 18,500 の項目 | [IEC 60050-151:2001 のプレビュー](https://www.vde-verlag.de/iec-normen/preview-pdf/info_iec60050-151%7Bed2.0%7Db.pdf) | 序文、VII ページ | 「It comprises about 18 500 terminological entries」 |
| 定義は仏、英、露。追加の言語は用語だけ | 同上 | 序文、VII ページ | 「In each entry the terms alone are also given in the additional IEV languages」 |
| 適切な用語がない言語は「.....」 | 同上 | 序文、IX ページ | 「the preferred term is replaced by five dots」 |
| Part 151 は日本語を含む 7 言語の用語を載せる | 同上 | まえがき、V ページ | 「terms are given in Chinese (cn), German (de), Spanish (es), Japanese (ja), Polish (pl), Portuguese (pt) and Swedish (sv)」 |
| 他の言語の定義の機能は 2022 年の終わりに加わった | [IEC SMB/8572/SBP](https://assets.iec.ch/further_informations/1231/SMB_8572_SBP_20251120_083027.html) | 本文 | 「this functionality was added in late 2022」 |
| 他の言語の定義はまだ少ない | 同上 | 本文 | 「A few definitions in other languages are already in the IEV.」 |
| JIS C 60050-551:2005 は MOD | [JIS C 60050-551:2005 のプレビュー](https://webdesk.jsa.or.jp/preview/pre_jis_c_60050_551_000_2005_j_ed10_ch.pdf) | 序文、1 適用範囲 | 「翻訳し、技術的内容を変更して作成した日本工業規格である」 |
| 定義に対応英語を参考に示す | 同上 | 3 定義 | 「なお、対応英語を参考として示す。」 |
| JIS C 0617 の 2〜5 部は IEC 60617 DB の MOD | [electronics/documentation/README.md](../../sources/standards/electronics/documentation/README.md) | 「JIS と IEC の対応」の節 | 「JIS C 0617-2〜-13 は、カタログでは MOD である」 |
| Electropedia の項目は取得できなかった | https://www.electropedia.org/ | なし | HTTP 403（WebFetch と curl） |
| COGA（Making Content Usable for People with Cognitive and Learning Disabilities）のユニット、バッチ、用語集の形 | [units.md](../../translation/standard/units.md)、[glossary.md](../../translation/standard/glossary.md) | 全体 | $t = (e(t), j(t), \mathrm{src}(t), \mathrm{note}(t))$ |

## 経緯

- 2026-11-21：docs/waiso/requirements.md、docs/waiso/survey/method.md、docs/translation/standard/units.md と glossary.md を参照した。
- 論点 1 は、WMT 2021、2023、2025 の概要論文、DiPMT、Moslem ら 2023 で調査した。WMT 2025 は 23 ページあり、要旨、1〜2 節、6 節を参照した。Bogoychev・Chen 2023（WMT 2023 の参加論文）も取得したが、使用しなかった。
- 論点 2 は、リポジトリーの Directives Part 2 と JIS Z 8301 のプレビューを参照した。JIS Z 8301 のプレビューは箇条 2 までで、箇条 7 の表はない。そのため、JSA の Webdesk の資料（手引 第 24 版、2018 年の説明会資料 2 本）から、JIS の形を取った。Directives Part 2 の txt は見え消し版で、削除した文と追加した文が混ざる。2021 年版の形は、変更の一覧と合わせて参照した。
- 論点 3 は、手引 第 24 版の表 1、表 2、表 8、8.8、8.9、資料 7、資料 8 を参照した。
- 論点 4 は、Electropedia が WebFetch と curl の両方で HTTP 403 を返した。そのため、IEC 60050-151 のプレビュー、JIS C 60050-551 のプレビュー、IEC TC 1 の戦略事業計画で調査した。
- JIS の資料から引いた文では、全角のカンマを読点の「、」に置き換えて写した。
- ファイルは、スクラッチパッドの新しいディレクトリーに置き、PyMuPDF を `-I` 付きの Python で実行して文字を抜き出した。
