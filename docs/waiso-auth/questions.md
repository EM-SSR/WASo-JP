# WAISO-Auth について、ユーザーに決定してもらう点

このドキュメントは、WAISO-Auth（以下 Auth）の設計のうち、調査で答えが出ず、ユーザーの判断で決定される点を挙げる。規格の利用規約への対応と、使う規格の選択も、ユーザーが決定する。問題の形と記号は [generalization.md](generalization.md) による。出典は「調査の名前「節の名前」」の形で示す。調査は [survey/](survey/README.md) にある。略語の元の用語は、generalization.md の「記号と略語」の表にある。この表にない略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| JSA | 日本規格協会 |
| SASIG PDQ、VDA | 自動車業界の団体 SASIG（Strategic Automotive product data Standards Industry Group）の製品データの品質（Product Data Quality）のガイドライン、ドイツ自動車工業会 |
| IPC | 電子回路の基板と組立ての規格を出す業界団体（Global Electronics Association。旧称は Association Connecting Electronics Industries） |
| NAFEMS、ESQMS | 有限要素法とシミュレーションの国際団体（National Agency for Finite Element Methods and Standards）、その品質マネジメントの規格（Engineering Simulation Quality Management Standard） |
| NASA、FDA | 米国航空宇宙局、米国食品医薬品局 |
| IDT、MOD | JIS が対応国際規格と一致（identical）、修正（modified） |
| GVP | CAx-IF の Geometric and Assembly Validation Properties（形状とアセンブリーの検証用のプロパティー） |
| JT | 3D モデルの軽量な交換の形式。ISO JT の名前 |
| PDF | Portable Document Format |
| USD、EUR | 米ドル、ユーロ |

## 質問と選択肢

各節の表は、質問ごとに、選択肢、選択肢を支える結果、選択したときの帰結を列挙する。

### 規格の利用規約

| 質問 | 選択肢 | 選択肢を支える結果 | 選択したときの帰結 |
|---|---|---|---|
| 1. ISO の内容を LLM に使うことを、どう扱うか | A：ISO か、会員団体の JSA か、認定された販売者から、許諾を得る | 許諾の相手は、この三つである（mechanical-drawing-standards「無料の範囲を LLM で使う条件」） | 許諾の条件と費用が決定されるまで、ISO の規格の $\pi(s)$ は不可のままである |
| | B：ISO の内容を LLM のコンテクストに置かない。規則は $(s, c)$ と、プログラムの検査で持つ | OBP の利用規約と iso.org の著作権の注記は、AI へのプロンプトと翻訳への使用を、別の許諾がない限り禁じる（同上） | LLM が判定する ISO の規則は、懸念事項（注意）に下がる。プログラムの検査は続く（generalization.md「コンテクストの組立て」） |
| | C：ISO の規格を外し、公開の資料（決定 768/2008/EC、NASA-STD-7009B、FDA のガイダンス、CAx-IF の推奨手順）を使う | NASA-STD-7009B と FDA の 2 本は全文が無料である（cae-standards「規格ごとの版、価格、無料の範囲」）。CAx-IF の推奨手順は公開されている（cad-model-checking「交換の検証：CAx-IF の検証用のプロパティー」） | ISO の規格の規則を、全て失う。失う規格は、機械製図と GPS の 20 本と、ISO 10303-59 である |
| 2. WAISO で既に訳した 5 本（ISO と ISO/IEC/IEEE）について、訳文と、訳文から作った規則を、どう扱うか | A：ファイルは保持し、質問 1 が決定されるまで LLM のコンテクストに置かない | 原文は、規格のページの「Read sample」で開く OBP の表示から取った。この表示は、同意の画面なしに開いた（[process/iso-iec-ieee の README](../sources/standards/process/iso-iec-ieee/README.md)） | [docs/waiso/rules/document-items.md](../waiso/rules/document-items.md) の規則のうち、表題欄の強いルールは、プログラムが判定を続ける |
| | B：訳文と、訳文から作った用語集の行を削除する | OBP の利用規約は、AI による翻訳を禁じる（mechanical-drawing-standards「無料の範囲を LLM で使う条件」） | 削除した訳文は戻せない。$\mathcal{S}_0$ の用語集を再作成する |
| | C：そのまま使う | 要件は、無料の範囲をまず和訳する（requirements.md「作業の順序」） | OBP の利用規約と合わない状態が続く |
| 3. IEC、IPC、JIS、ASME の内容を LLM に使うことを、どう扱うか | A：利用規約を確認するまで、$\pi(s)$ を未確認とし、ISO と同じに扱う | JSA のプレビューの全ページに、無断の複製と転載を禁じる注記がある。JIS と ASME の AI の条件は確認していない（mechanical-drawing-standards「無料の範囲を LLM で使う条件」） | IEC、IPC の WAISO の訳文と規則も、LLM のコンテクストから外れる |
| | B：発行元ごとに規約を確認してから決め、それまでは今の WAISO の使い方を続ける | IEC の 4 本は販売ページの概要だけを訳した。IPC の 9 本は目次と本文の 1 ページ目を訳した（[docs/waiso/translation.md](../waiso/translation.md)「18 本の規格の発行元ごとの訳す範囲」） | 確認する作業が、和訳の前に入る |

### 機械の規格

| 質問 | 選択肢 | 選択肢を支える結果 | 選択したときの帰結 |
|---|---|---|---|
| 4. 寸法と幾何公差の基準を、どの体系にするか | A：ISO GPS | JIS は ISO GPS に従う。表の GPS の JIS は全て ISO の IDT か MOD である（mechanical-drawing-standards「二つの体系がある要素：ISO GPS と ASME Y14.5」） | 既定は独立の原則である。GPS の規格は、ISO 8015 を基本に 8 本に分かれる |
| | B：ASME Y14.5 | 主な規格は 1 本で、既定の Rule #1 が形状を抑える（同上） | 本文は USD 380 で、無料の範囲は製品ページの説明文だけである |
| | C：成果物ごとに、図面が宣言した体系で審査する | 二つは既定の規則が違うので、一つの成果物の中で混ぜられない（同上） | 規則と $\theta_q$ を、二つの体系の分だけ持つ |
| 5. CAD で審査する製品の定義を、どれにするか | A：2D の図面 | JIS B 0001 は、主に部品図と組立図を規定する（mechanical-drawing-standards「WAISO の工程とドキュメントの規格 5 本を機械の設計に当てはめる」） | 図面の表示は、LLM か人間が読む |
| | B：3D モデルの意味を持つ PMI | 意味を持つ PMI は、要素の数、文字列、関係の数で照合できる（cad-model-checking「PMI の適合：意味を持つ PMI と検証用のプロパティー」） | 規格は ISO 16792 か ASME Y14.41、STEP は AP242 になる |
| | C：両方 | 2015 年の試験では、STEP、JT、3D PDF の全ての変換に有意な差があった（cad-model-checking「NIST の PMI の試験」） | 図面とモデルの一致を確認する規則が増える |
| 6. 解析の報告書を審査する規格を、どれにするか | A：NASA-STD-7009B と FDA の 2016 年と 2023 年のガイダンス | 全文が無料で、報告の項目を規定する（cae-standards「規格ごとの版、価格、無料の範囲」「解析の報告書に求める記録」） | 記録の規則は今作れる。V&V の式は公開の論文から作る |
| | B：ASME V&V 10、20、40 | V&V の式と信頼性の評価の手順を規定する（cae-standards「V&V の手順の式」） | 本文の購入が必要である（USD 60、72、85） |
| | C：A と B に、品質管理の規格（NAFEMS ESQMS、日本計算工学会 HQC001）を追加する | ESQMS は ISO 9001:2015 の構成に従い、組織の手順を規定する（cae-standards「解析の報告書に求める記録」） | 審査の対象に、組織の手順の記録が入る |

### 成果物、検査のツール、購入、しきい値

| 質問 | 選択肢 | 選択肢を支える結果 | 選択したときの帰結 |
|---|---|---|---|
| 7. CAD の成果物の形式と、検査のツールを、どれにするか | A：STEP AP242 を SFA と OCCT で検査する | SFA は構文と PMI と検証用のプロパティーを、OCCT は形状の妥当性と質量の性質を検査する（cad-model-checking「オープンソースのツール」） | 解析の報告書は、qmd の数値の欄から読む |
| | B：A に FreeCAD の Part CheckGeometry を追加する | FreeCAD は OCCT の検査を使い、面積、体積、重心を表示する（同上） | 検査の結果は、A と同じ OCCT の検査から出る |
| | C：A に、メッシュと解析の結果（AP209）の検査を追加する | SFA は AP209 のモデルと結果を表示できる（cad-model-checking「これから確認する点」） | 検査を作れるかは、まだ確認していない |
| 8. CAD の規格のうち、本文を買う規格 $B_{\text{CAD}}$ をどれにするか | A：今は買わない | WAISO の決定 8 は、無料の範囲を先に訳し、購入を後に回した | 規則の水準は、知識か無料にとどまる |
| | B：ISO 10303-59 と、質問 4〜6 で選択した規格を買う | ISO 10303-59 は形状の 86 の基準を規定する。しきい値の等号は本文で確認する（cad-model-checking「形状の品質：ISO 10303-59、SASIG PDQ、VDA 4955」） | 買った規格は、$\mathrm{raise}(s)$ で水準を本文に上げる |
| 9. CAD の形状品質のしきい値 $\theta_q$ を、どこから取るか | A：PTC Creo の GeomIntegrityCHECK の既定の値 | 小さい曲線は 0.020 mm、小さい曲面は 0.200 mm である（cad-model-checking「形状の品質：ISO 10303-59、SASIG PDQ、VDA 4955」） | 値は一つの CAD の製品の既定である |
| | B：SASIG PDQ か VDA 4955 を買い、その値を使う | SASIG PDQ V3.0 は、形状の基準を ISO 10303-59 に置き換えた（同上）。PDQ2_V3R0 の価格は EUR 520 である（cad-model-checking「これから確認する点」） | 購入が必要である |
| | C：案件ごとにユーザーが決め、理由と共に記録する | ISO 10303-59 は、しきい値の選択をユーザーに任せる。GVP の産業の例では、重心の許容差は相対値で 0.1 % である（cad-model-checking「交換の検証：CAx-IF の検証用のプロパティー」） | 決定した値は、規則の変更として人間が承認する |

### 所見と判定

| 質問 | 選択肢 | 選択肢を支える結果 | 選択したときの帰結 |
|---|---|---|---|
| 10. 所見の分類を、どれにするか | A：17021-1 の 4 区分 | 17021-1 は、重大な不適合、軽微な不適合、懸念事項、改善の機会に分割する（conformity-assessment「審査の指摘の分類と記録の形」） | 差戻しと注意の境を、区分から決定する |
| | B：WAISO の差戻しと注意 | WAISO の決定 7 は、根拠の水準で扱いを分割する | 17021-1 の重大と軽微の違いは記録しない |
| | C：4 区分を使い、重大と軽微を差戻しに、懸念事項を注意にする | generalization.md「所見の分類と扱い」の式 | 規則ごとに、重大かどうかの印と件数の上限 $n_q$ を持つ |
| 11. 判定の値 $\mathcal{Z}$ を、どれにするか | A：2 値（合格、違反） | OSCAL の所見の状態は satisfied か not-satisfied である（compliance-checking「規則と審査の結果を持つ共通のモデル（OSCAL）」） | データの不足は、違反か合格のどちらかに入る |
| | B：5 値（合格、違反、情報不足、人の確認、対象外） | ARCHER は 5 値で判定した。データがない場合の値 unknown が必要である（compliance-checking「LLM による適合検査と規則の生成」「建築の BIM の自動適合テスト」） | 情報不足と人の確認は、懸念事項として出る |
| 12. LLM の判定者の系統と数を、どれにするか | A：同じモデルで、別のコンテクストのエディター 1 体 | 17065 は、評価に関わらない人に、レビューと決定をさせる（conformity-assessment「適合性評価の機能」） | 呼出しの数は今の WAISO と同じである |
| | B：別の系統の 3 モデルの多数決 | PoLL では、3 データセットの全てで、3 モデルの多数決の方が、GPT-4 単独より人の判定とよく一致した。多数決の費用は、GPT-4 単独の 7 分の 1 未満であった（compliance-checking「判定の分類の方法と、誤った指摘の抑え方」） | 管理システムが、複数のモデルの提供元を呼ぶ |

### WAISO の分割の方法、工程、共有する規格

| 質問 | 選択肢 | 選択肢を支える結果 | 選択したときの帰結 |
|---|---|---|---|
| 13. 今の WAISO を、Auth と WAISO-for-PCB にどう分割するか（名前は英語） | A：Auth を新しく作り、今の WAISO を PCB のプロファイルにする。追加するのは、docs/waiso-auth、src/WAISO-Auth、スキル waiso-auth である。docs/waiso、src/WAISO-harness、スキル waiso は、PCB として保持する | 移るものと残るものは、[generalization.md](generalization.md)「今の WAISO を分割する先」にある | 今のパスとスキルの名前は変わらない |
| | B：全てを改名する。docs/waiso-pcb、src/WAISO-for-PCB、スキル waiso-pcb にする | 要件は、WAISO が WAISO-for-PCB に当たるとする（requirements.md「作るもの」） | 今のリンクとスキルの登録を、全て修正する |
| | C：一つのパッケージ src/WAISO-Auth の下に、プロファイルのディレクトリー pcb と cad を置く。スキルは waiso-auth の 1 本にする | Auth とプロファイルの組 $H_d = (\mathsf{A}, \Pi_d)$（[generalization.md](generalization.md)「分野によらない部分と、分野のプロファイル」） | スキルの説明が、分野ごとの手順を含む |
| 14. CAD の工程の列 $\Phi_{\text{CAD}}$ を、どれにするか | A：PCB と同じ ECSS のレビューの列 | WAISO の決定 1 は、ECSS のレビューの列を $\Phi$ にした | 工程の表を、二つの分野で共有する |
| | B：解析の報告書には、FDA 2023 の評価の手順を追加する | FDA 2023 は、信頼性の評価を 9 段に分割する。NASA は記録を開発と使用の段階に分割する（cae-standards「要件との対応」） | 工程の表を、プロファイルごとに持つ |
| 15. ISO 7200、29845、ISO/IEC/IEEE 15288、15289、29148 の 5 本を、CAD の規格にも入れるか | A：入れる | 5 本は、発行元の要旨の上では機械の設計にも当てはまる（mechanical-drawing-standards「WAISO の工程とドキュメントの規格 5 本を機械の設計に当てはめる」） | 表題欄、ドキュメントの種類、要求の文の検査を、CAD でも使う |
| | B：入れない | JIS B 0001 の引用規格に、ISO 7200 と 29845 に対応する JIS はない（同上） | CAD の表題欄の規格は、ISO 7200 と別に選択する |

## 入れなかった質問

調査の「これから確認する点」のうち、次の種類は調査すれば答えが出るので、上の表に入れなかった。一覧は generalization.md「調査で確認する点」にある。

- 規格の版、価格、改訂の予定：17065 第 2 版、ISO 10303-59 の第 5 版、VDA 4955、JIS B 0405 と B 0419
- 規格の本文で決定される点：ISO 10303-59 のしきい値の等号、V&V 20 の式、V&V 40 の因子、JIS B 0024 の附属書 JA
- 既存の研究か実験で決定される点：LLM と監査員の所見の一致、解析の前提を LLM が判定する精度、規格のドキュメントでの多数決と反論の効果
- 利用規約の条件：ISO、JSA、ASME が LLM での使用を許諾する条件。許諾を求めるかは、質問 1 と 3 で決定する

このうち、購入か利用規約への同意が必要な点は、質問 1、3、8 の決定の後に調査する。
