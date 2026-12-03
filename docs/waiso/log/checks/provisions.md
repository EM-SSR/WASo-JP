# 検査 4「規定の種類が同じ」の結果

項目 4 は成り立つ。照らした全ての文で、訳文の文末の種類が対応表 V の種類と同じである。

2026-11-21 に、対応表の版 2 で検査をやり直した。対応表 V は、規定の種類と日本語の文末の形の対応表で、[forms.md](../../../md-ref/WAISO-JP/forms.md) にある。版 2 は、可能の種類に、注記の中の may と、起こり得ることを表す may の 2 行を足した。訳文は、[fixes-v2.md](../fixes-v2.md) の箇所と個別の指示の箇所を直した後のものである。

## 照らした文

原文から、次の語を含む文を拾った。

- shall
- should
- may
- can（cannot を含む。）
- must

拾った文ごとに、訳文の対応する文の文末を、V の形と照らした。

- 拾った文は 82 文である。原文は 1 回目の検査から変わっていないので、拾った文も 1 回目と同じである。82 文のうち、次の 6 文は照らす対象から外した。残りの 76 文を照らした。
  - 目次の項目の語（IPC-2221 の toc#01 の「Shall」、toc#02 の「“TO” Can」、IPC-A-610 の toc#01 の「Should」）
  - 語そのものを説明する文（IPC-2152 の 1.3 の「‘‘Shall,‘‘ the imperative form of the verb, is used …」など 3 文）
- 一つの文に助動詞が幾つかあるときは、文末を決める助動詞で照らした。
- 文末でない箇所（定義の連体修飾）の can は、V の形と照らしていない。この節の最後の「文末でない can」に挙げた。
- 1 回目の検査の後に文末を直した文は、2 文である（次の表の 15 と 16）。ほかの 74 文の文末は、1 回目の検査の時点から変わっていない。訳文の前後の差分で確かめた。this document の訳語などを直した文はあるが、直したのは文末より前の語である。
- 照らした 76 文のほかに、IPC-6012 の 1.2.1 の can を、文末の can として照らした（次の表の 17）。この can は、1 回目の検査では連体修飾にあった。訳文のレビュー（review-60 の 3-2）で文を二つに分けたので、文末になった。

## V の形と照らした結果

照らした 76 文と、表の 17 の文の全てで、訳文の文末の種類が V の種類と同じである。1 回目の検査で V の形と合わなかった 15 文は、次のとおりになった。

- 1 から 14 の文は、原文の may が許しでなく、起こり得ることを表す。版 2 の V は、この may を可能の行（may（注記の中）、may（起こり得ること））で訳すとするので、V の形と合う。
- 15 の文は、can を事実の形で訳していた。ISO/IEC/IEEE 29148 の 3.1 の同じ注記に合わせて、可能の形に直した。
- 1 回目の検査で V の形（許容）に合うとした ISO/IEC/IEEE 29148 の 3.1.7 の may は、注記の中の may である。版 2 の V に合わせて、可能の形に直した（16）。

| # | 規格 | ユニット | 原文 | V の種類 | 訳文の文末 |
|---:|---|---|---|---|---|
| 1 | IPC-7351 | 1.1 | Caution: … individual component data sheets may not meet standardized component outlines | 可能（起こり得ること） | 合わない場合がある |
| 2 | IPC-7351 | 1.1 | Note 2: This may also be relevant when … | 可能（注記の中） | 関係することがある |
| 3 | IPC-7351 | 1.1 | Note 4: Greater mass may require slower process speed | 可能（注記の中） | 必要とすることがある |
| 4 | IPC-7351 | 1.1 | Note 5: … the lands … may not apply … and may need to be increased … | 可能（注記の中） | 必要が生じることもある |
| 5 | IPC-7351 | 1.1 | Note 5: … considering additional measures may be necessary. | 可能（注記の中） | 必要になることがある |
| 6 | IPC-7352 | 1.1 | Caution: … individual component datasheets may not meet … | 可能（起こり得ること） | 合わない場合がある |
| 7 | IPC-7352 | 1.1 | Note 2: This may also be relevant when … | 可能（注記の中） | 関係する場合がある |
| 8 | IPC-7352 | 1.1 | Note 4: … the lands … may not apply … and may need to be altered … | 可能（注記の中） | 必要になる場合もある |
| 9 | IPC-7352 | 1 | Adjustments to the information in this guideline may be required … | 可能（起こり得ること） | 必要になる場合がある |
| 10 | IPC-A-610 | 1.1 | … related IPC documents that the user may want to be familiar with … | 可能（起こり得ること） | 知っておきたい場合がある |
| 11 | IPC J-STD-001 | 1.2 | Standards may be updated at any time, … | 可能（起こり得ること） | 更新されることがある |
| 12 | IPC J-STD-001 | 1.3 | … end-use environment may be uncommonly harsh, … | 可能（起こり得ること） | 過酷な場合もある |
| 13 | ISO 29845 | 1 | NOTE … may not always apply all ISO rules … | 可能（注記の中） | 従っていない場合がある |
| 14 | IPC-2152 | 1.4.2 | The insulating material upon which a conductive pattern may be formed | 可能（起こり得ること） | 形成することがある（連体修飾） |
| 15 | ISO/IEC/IEEE 15288 | 3 | NOTE Definitions for other system and software engineering terms can be found in ISO/IEC/IEEE 24765 … | 可能 | 見付けることが可能である |
| 16 | ISO/IEC/IEEE 29148 | 3.1.7 | Note 1 to entry: … and may limit or modify the design. | 可能（注記の中） | 変更することがある |
| 17 | IPC-6012 | 1.2.1 | IPC-A-600, which contains figures, illustrations and photographs that can aid in the visualization of … | 可能 | 助けになる場合がある |

- 1、4、6、8、13 は may not である。どの文も、not は may でなく後ろの動詞に係り、「…しないことが起こり得る」を表す。そのため、forms.md の「訳すときの注意」にある may not（禁止か、否定の許容か）には当たらない。可能の行の形で訳している。
- 4、8、12 の文末は、V の形「…ことがある」「…場合がある」に「も」を入れた形（…こともある、…場合もある）である。種類は可能で、V の種類と同じである。

## 注記の中の may

注記（NOTE、Note N、Note N to entry）の中の may は 10 個で、7 個の注記に出る。10 個とも、可能の形で訳している。

| 規格 | ユニット | 注記 | may の数 | 訳した種類 |
|---|---|---|---:|---|
| ISO 29845 | 1 | NOTE | 1 | 可能 |
| ISO/IEC/IEEE 29148 | 3.1.7 | Note 1 to entry | 1 | 可能（版 2 に合わせて直した） |
| IPC-7351 | 1.1 | Note 2 | 1 | 可能 |
| IPC-7351 | 1.1 | Note 4 | 1 | 可能 |
| IPC-7351 | 1.1 | Note 5 | 3 | 可能 |
| IPC-7352 | 1.1 | Note 2 | 1 | 可能 |
| IPC-7352 | 1.1 | Note 4 | 2 | 可能 |
| 合計 | | | 10 | 可能 10 |

注記の外の Caution（IPC-7351 と IPC-7352 の 1.1）にも may が 1 個ずつあり、どちらも可能で訳した。

fixes-v2.md の「注記の may の箇所」に従い、注記の may を許容の形（…してもよい、…してよい、…差し支えない）で訳した箇所を訳文で探した。該当したのは ISO/IEC/IEEE 29148 の 3.1.7 の 1 か所だけで、この箇所を直した。

## 注記と注意の中の要求、推奨、許容の文

forms.md は、注記、例又は注の中に規定の文があったときに、その文の箇所をログに書くとする。ここでの規定の文は、次の種類の文である。

- 要求
- 推奨
- 許容

IPC-7351 と IPC-7352 の Caution（注意）も、注記と同じく本文に添えた文なので、ここに入れた。該当するのは、注記の 4 文と注意の 2 文で、合わせて 6 文である。どれも、V の形で訳している。1 回目の検査で入れた ISO/IEC/IEEE 29148 の 3.1.7 は、may を可能の種類にしたので、この表から外した。

| 規格 | ユニット | 箇所 | 原文 | 種類 | 訳文の文末 |
|---|---|---|---|---|---|
| IPC-7351 | 1.1 | Note 1 | Designers should refer to … | 推奨 | 参照することが望ましい |
| IPC-7351 | 1.1 | Caution | Users should be aware that … | 推奨 | 認識しておくことが望ましい |
| IPC-7351 | 1.1 | Note 2 | Adjustments … have to be carried out by the user. | 要求 | 行わなければならない |
| IPC-7352 | 1.1 | Note 1 | Designers should refer to … | 推奨 | 参照することが望ましい |
| IPC-7352 | 1.1 | Caution | Users should be aware that … | 推奨 | 認識しておくことが望ましい |
| IPC-7352 | 1.1 | Note 2 | Adjustments … should be carried out by the user. | 推奨 | 調整することが望ましい |

## 文末でない can

定義の連体修飾にある can は、次のように訳している。V は文末の形の表なので、照らしていない。

| 規格 | ユニット | 原文 | 訳文 |
|---|---|---|---|
| ISO 29845 | 3.1.1 | information that can be managed and interchanged | 管理し、…やり取りできる、…情報 |
| ISO/IEC/IEEE 15289 | 3.1.6 | rules on which a judgment or decision can be based, or by which … can be evaluated | 根拠にできる規則、…評価に使える規則 |
| ISO/IEC/IEEE 29148 | 3.1.2 | characteristic … that can be distinguished | 区別可能なもの |
| IPC-2152 | 1.4.10 | current that can be carried continuously | 流すことが可能な最大の電流 |
