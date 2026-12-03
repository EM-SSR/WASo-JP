# 検査 3「訳語がそろう」の結果

## 範囲

このファイルは、検査の項目 3「訳語がそろう」の結果と、検査の方法を書く。対象は、18 本の規格の 158 個の訳文である。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [docs/waiso/translation.md](../../translation.md) | 検査の項目「訳語がそろう」と、例外の手順 |
| [glossary.md](../../../md-ref/WAISO-JP/glossary.md) | 用語集の索引 |
| [fixes-v2.md](../fixes-v2.md) | 版 2 で修正した訳文の箇所 |
| [README.md](README.md) | 検査の結果の一覧 |

## 結論

terms.py が外れを出したので、項目 3 の式は成り立たない。terms.py は、外れを 110 行出した。ファイルと英語の組の重なりを除くと、外れは 90 件である。90 件の外れは、どれも訳文を修正しない箇所である。3 件は、terms/ のログに例外として書いた箇所である。87 件は、別の意味の語などである。主なものは、次の三つである。

- 用語集の語と字が同じで、別の意味に使った箇所
- 決まった語や固有の名前の一部
- 活用した形の語
版 2 の訳語と違う箇所は、残っていない。

## 検査の方法

2026-11-21 に、用語集の版 2 で検査をやり直した。用語集は、索引の [glossary.md](../../../md-ref/WAISO-JP/glossary.md) と、glossary/ の 4 本の表である。検査した訳文は、次の三つに従って修正した後の訳文である。修正した箇所は、[v2-revision.md](v2-revision.md) にある。

- [fixes-v2.md](../fixes-v2.md) の箇所
- 訳文のレビュー（review-60）の指摘
- メインエージェントが決めた追加の箇所（fixes-v2.md の「追加の箇所」）

規格ごとに、次を実行した。terms.py は、索引を渡すと glossary/ の 4 本の表も読む。

```
python tools/check/terms.py .work/units/waiso/{規格} docs/md-ref/WAISO-JP/{群}/{規格} --glossary docs/md-ref/WAISO-JP/glossary.md
```

- terms.py は glossary-subset.md を原文として読み、「訳文のファイルがない」と出す。これは検査から外した。そのほかの組では、全て訳文のファイルがあった。
- 用語集に同じ英語の行が 2 行ある語（document、product）では、terms.py は、1 か所の外れを 2 行で出す。次の表の「件数」は、ファイルと英語の組の重なりを除いた数である。
- 外れは、次の 2 種類に分けた。
  - ログの例外：docs/waiso/log/terms/ のログに、例外として書いた箇所
  - 別の意味の語など：訳文は修正しない。主なものは、次の三つである。
    - 用語集の語と字が同じで、別の意味に使った箇所
    - 決まった語や固有の名前の一部
    - 活用した形の語

2026-11-21 の作業では、次の三つを記録していない。

- terms.py の版
- Python の版
- 訳文の改訂の記号

## 規格ごとの結果

| 規格 | terms.py の出力の行 | 件数 | ログの例外 | 別の意味の語など |
|---|---:|---:|---:|---:|
| ISO 29845 | 8 | 7 | 0 | 7 |
| ISO 7200 | 5 | 4 | 0 | 4 |
| ISO/IEC/IEEE 15289 | 9 | 8 | 0 | 8 |
| ISO/IEC/IEEE 15288 | 16 | 9 | 0 | 9 |
| ISO/IEC/IEEE 29148 | 11 | 8 | 0 | 8 |
| IEC 61082-1 | 2 | 2 | 0 | 2 |
| IEC 60617 | 2 | 2 | 0 | 2 |
| IEC 81346-1 | 3 | 3 | 0 | 3 |
| IEC 81346-2 | 1 | 1 | 0 | 1 |
| IPC-2221 | 5 | 5 | 0 | 5 |
| IPC-2152 | 7 | 5 | 1 | 4 |
| IPC-7351 | 5 | 4 | 0 | 4 |
| IPC-7352 | 3 | 2 | 0 | 2 |
| IPC-2611 | 5 | 5 | 1 | 4 |
| IPC-2612 | 3 | 2 | 0 | 2 |
| IPC-6012 | 8 | 8 | 1 | 7 |
| IPC J-STD-001 | 8 | 6 | 0 | 6 |
| IPC-A-610 | 9 | 9 | 0 | 9 |
| 合計 | 110 | 90 | 3 | 87 |

fixes-v2.md の箇所と追加の箇所のうち、fixes-v2.md が訳文を修正するとした箇所は、全て版 2 の訳語に修正した。修正した語のうち、terms.py が外れとして出した箇所は、全て上の 2 種類のどちらかに入る。

## ログの例外（3 件）

fixes-v2.md の「terms/ のログに例外として書く箇所」の 3 か所である。docs/waiso/log/terms/pcb/ の terms-{規格}.json に、キー exception を true にした項目を追加した。例外にした理由は、キー reason に書いた。

| 規格 | ファイル | 英語 | 用語集の訳語 | 訳文の語 | 理由 |
|---|---|---|---|---|---|
| IPC-2611 | toc.qmd | organization | 組織 | 国際標準化機構 | 機関の名前の一部なので、機関が使う日本語の名前で訳した |
| IPC-2152 | 1.4.8.qmd | interface | インターフェース | 界面 | 固体と流体の境目を指すので、interface（物の境目）の行で訳した |
| IPC-6012 | toc-01.qmd | interface | インターフェース | 界面 | 図 3-49 で穴壁と穴埋め材料の境目を指すので、同上 |

terms.py は、括弧を付けた英語の欄（interface（物の境目））を、括弧ごと一つの語として原文から探す。そのため、物の境目の行は原文に該当せず、interface の行だけが該当する。

## 別の意味の語など（87 件）

訳文は修正しない。理由ごとにまとめた。

| 理由 | 英語（用語集の訳語） | 箇所（規格とファイル） | 訳文の語 |
|---|---|---|---|
| 版を改めることを指し、改訂した版を指さない | revision（改訂版） | IEC 61082-1、IEC 81346-1、IEC 81346-2 の catalog-abstract（technical revision）、IPC-2611 の 1 と toc（revision control など）、IPC-7351 の toc-01（Revision Level Changes）、ISO 7200 の toc（Revision index）、ISO/IEC/IEEE 29148 の foreword-changes（this revision） | 改訂、改訂記号 |
| this document を、用語集で this document に割り当てた訳語「この規格」で訳した | document（ドキュメント） | ISO/IEC/IEEE 15288 の 1、3、3.15、toc、ISO/IEC/IEEE 15289 の 3.1、ISO/IEC/IEEE 29148 の 1、3.1、IPC-2152 の 1、1.1、IPC-2612 の 1.1、IPC-7351 の 1、IPC-7352 の 1、IPC J-STD-001 の 1.1、1.2、ISO 29845 の 3、ISO 7200 の 3 | この規格 |
| 規格を指す documents を「規格」と訳した | document（ドキュメント） | ISO/IEC/IEEE 29148 の foreword-changes（the two documents） | 二つの規格 |
| 決まった言い回しの「For the purposes of this document」を、JIS の形で訳した | purpose（目的） | ISO 29845 の 3、ISO 7200 の 3、ISO/IEC/IEEE 15288 の 3、15289 の 3.1、29148 の 3.1 | …で用いる用語及び定義は、次による、…を適用する |
| 用途の意味で使った | purpose（目的） | IPC-2221 の 1.2（ordering purposes） | 注文のために |
| work product を一つの語として訳した。用語集は、product の注記に、3.32 を work product と呼ぶと書いている | product（製品） | ISO/IEC/IEEE 15288 の 3.6、3.7 | 作業成果物 |
| 固有の名前の一部 | product（製品）、system（システム）、manufacturer（製造業者） | ISO/IEC/IEEE 15288 の toc（Product line engineering）、IPC J-STD-001 の 1.4（International System of Units）、IPC-6012 の toc-01（National Electrical Manufacturers Association） | プロダクトラインエンジニアリング、国際単位系、米国電機工業会 |
| 情報やファイルの形式を指し、図面の様式を指さない | format（様式） | IEC 60617 の catalog-abstract（GIF, DWG, and EPS formats）、IPC-2611 の 1.2（electronic format）、IPC-7351 の toc-01（Carrier Package Format）、ISO/IEC/IEEE 15288 の 1、15289 の 1、29148 の 1 | 形式、電子データ、表示形式 |
| 表す、表現するという行為を指し、寸法と単位の表記を指さない | presentation（表記） | IEC 61082-1 の catalog-abstract、ISO 29845 の 1、3.1.3、3.1.14、toc、ISO 7200 の 3.6、ISO/IEC/IEEE 15289 の 1 | 表す、表現、表現形式、表示 |
| 導入の意味の introduction で、序文を指さない | introduction（序文） | IEC 81346-1 の catalog-abstract | 導入した |
| ドキュメントを作る行為を指す | documentation（ドキュメンテーション） | IEC 81346-1 の catalog-abstract | ドキュメントを作成する |
| 図面を指す plans | plan（計画） | IEC 60617 の catalog-abstract（installation plans） | 配置図 |
| 動詞の plan | plan（計画） | ISO/IEC/IEEE 29148 の 1（plan to use） | 使う予定の |
| 整理する行為を指す | organization（組織） | ISO/IEC/IEEE 29148 の 3.1.10 | 整理した |
| 規定の種類の要求（shall）を指す。用語集は、requirement の注記で、規定の種類の「要求」を別の語とする | requirement（要件） | IPC-2152 の 1.3 | 要求 |
| 状態の意味で使った | condition（条件） | IPC-6012 の 1.2.1、IPC-A-610 の 1.1、IPC J-STD-001 の toc-01（Other Visual Conditions） | 状態 |
| 量の意味で使った | entity（エンティティー） | IPC-2221 の 1.3.1（metric entity） | メートル法の量 |
| 源の意味で使った。はんだ供給側は、用語集で solder source side に割り当てた訳語である | source（出典） | IPC-2152 の toc-01（Voltage Sources）、IPC-2221 の toc-01（Source Data）、IPC-A-610 の toc-01、toc-03、IPC J-STD-001 の toc-01（Solder Source Side、Static Charge Sources） | 電圧源、ソースデータ、はんだ供給側、発生源 |
| 委員会が扱う範囲を指し、規格の箇条の適用範囲を指さない | scope（適用範囲） | ISO/IEC/IEEE 15289 の foreword-changes（the scope of ISO/IEC JTC 1/SC 7） | 対象範囲 |
| generic document type を一つの語として訳した | document type（ドキュメントの種類） | ISO/IEC/IEEE 15289 の 1、3.1.14 | ドキュメントの総称型 |
| 異物を表す決まった語 FOD（Foreign Object Debris）の一部 | object（オブジェクト） | IPC-A-610 の toc-01、toc-03、IPC J-STD-001 の toc-01 | 異物 |
| 絶縁の材料と性質を指し、電線の被覆を指さない | insulation（絶縁被覆） | IPC-2221 の toc-01、toc-02（Insulation Resistance など）、IPC-6012 の toc-01、toc-02、IPC-A-610 の toc-03（Electrical Insulation Coating） | 絶縁物、絶縁抵抗、絶縁材料、電気絶縁 |
| 耐電圧という決まった語の一部 | dielectric（誘電体） | IPC-6012 の toc-02（Dielectric Withstanding Voltages） | 耐電圧 |
| 銅で埋めたマイクロビアの表面の盛り上がりを指し、リードの突き出しを指さない | protrusion（突き出し） | IPC-6012 の toc-02 | 突起 |
| 図面の種類の名前 | fabrication（製造） | ISO 29845 の toc（Fabrication drawing） | 製作図 |
| 線図でなく、切り欠いた図を指す | diagram（線図） | IPC-7351 の toc-01（Break-Away Diagram） | 切り欠き図 |
| 指サック（finger cot）の Cots である。略語の COTS（commercial off-the-shelf、市販品）とは別の語である | COTS（COTS） | IPC-A-610 の toc-03（Finger Cots） | 指サック |
| 鉛の元素記号の Pb である。プリント配線板の PB とは別の語である。terms.py は大文字と小文字を同じに扱う | PB（プリント配線板） | IPC-7352 の toc、IPC-A-610 の toc-01 | 鉛はんだ、鉛フリー |
| 語を活用した形。terms.py は「含む」の字のままを探す | include（含む） | ISO/IEC/IEEE 15289 の 1、IPC-2611 の 1.1、IPC-2612 の 1.2、IPC-6012 の 1.3.2 | 含まない、含めてもよい、含まなければならない、含んでもよい |
| 原文が略語だけを書いているので、訳文も略語のままにした（メインエージェントの決定） | BTC（底面端子部品） | IPC-A-610 の toc-03（Dimensional Criteria – BTC） | BTC |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 87 件の種類を具体的に箇条書で書いた。変更の履歴の節を追加した。範囲と参照するドキュメントの節を追加した。ツールの版を記録していないことを書いた。範囲の節に対象を書き、結果を結論の節に移した |
