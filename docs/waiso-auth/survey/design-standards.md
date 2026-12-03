# デザインの規格の調査報告：版、計算できる量、美しさの評価、成果物の形

このトピックは、WAISO-Auth の要件のうち、次の三つの項目に関わる。

- **作成するもの**：waiso-for-design は、人間の視覚、聴覚などの感覚と認知に合い、美意識にも合うデザインを、規格に基づいて提供する。
- **規格**：デザインの分野の規格は依頼の表にない。調査は候補を探し、使用する規格はユーザーが決定する。
- **一般化**：分野 Design のプロファイル $\Pi_{\text{Design}} = (d,\ \mathrm{Fmt}_d,\ Y_d,\ K'_d,\ \Phi_d,\ \Delta_d,\ \Theta^{0}_d)$ を、[formalization/tree.md](../formalization/tree.md) の形で記載する。

出典の記録は [design-standards-evidence.md](evidence/design-standards-evidence.md) にある。重なる調査は [compliance-checking.md](compliance-checking.md) で、判定者の分類の方法はそのファイルにある。ドキュメントの形は [method.md](method.md) による。表の版、価格、状態は、2026-11-24 に発行元の公式ページで確認した。確認できなかった項目は、表に「確認できず」と記載した。「決定 N」は [decisions.md](../decisions.md) の番号である。

| 略語 | 元の用語 |
|---|---|
| WCAG | Web Content Accessibility Guidelines。W3C のウェブコンテンツのアクセシビリティー指針 |
| DTCG | W3C の Design Tokens Community Group |
| LUFS、LU、dBTP | ラウドネスの単位（Loudness Units relative to Full Scale。BS.1770 は LKFS と記載する。）、ラウドネスの差の単位、true-peak のレベルの単位 |
| LLM、VLM | 大規模言語モデル、Vision-Language Model（視覚と言語のモデル） |
| ITU、EBU、CIE | 国際電気通信連合、欧州放送連合、国際照明委員会 |
| SRR〜ORR | 欧州宇宙標準化協力機構（ECSS）のレビューの列。[docs/waiso/formalization.md](../../waiso/formalization.md) の表による |

## 報告の概要

1. ISO と ISO/IEC の 26 本のうち、価格の欄が 0 の ISO/IEC 40500 を除く 25 本は、スイスフラン（CHF）で 44〜227 である。ISO/IEC 40500:2025 は、WCAG 2.2 をそのまま国際規格にしたものである。W3C の WCAG 2.2 の全文は、無料で参照できる。この調査では、日本規格協会（JSA）と日本産業標準調査会（JISC）のサイトに接続できなかった。そのため、対応する JIS は確認できていない。
2. 式と既定のしきい値を公開の資料で確認できた量は五つで、「プロファイル」の節の $\Theta^{0}$ の表にある。CIEDE2000 の色差は、式を確認した。どれもオープンソースのツールで計算できる。
3. VLM の美しさの評定と人の評定の相関は、Pearson の $r$ で 0.21〜0.62 であった。デザイナー同士の一致は、Krippendorff の $\alpha$ で 0.37 であった。美しさの規則は人間が判定し、LLM が判定した所見は懸念事項に分類する（仮説）。
4. 成果物の形の候補は、「プロファイル」の節の $\mathrm{Fmt}$ の 7 個である。トークンからはコントラスト比と色差を、音声からはラウドネスと true-peak を、ファイルだけで計算できる。

## 規格ごとの版、価格、無料の範囲

価格の単位は CHF である。無料の範囲の記号は、O が ISO の OBP（Online Browsing Platform）で冒頭の一部を試し読みできること、W が全文をログインなしで参照できることを表す。

| 規格 | 内容 | 版、発行、ページ数 | 価格 | 無料 |
|---|---|---|---|---|
| ISO 9241-11:2018 | ユーザビリティーの定義と概念 | 第 2 版、2018-03、29 | 159 | O |
| ISO 9241-110:2020 | 対話の原則 | 第 2 版、2020-05、32 | 159 | O |
| ISO 9241-112:2025 | 情報の提示の原則（視覚、聴覚、触覚） | 第 2 版、2025-06、18 | 100 | O |
| ISO 9241-125:2017 | 情報の視覚的な提示 | 第 1 版、2017-09、40 | 181 | O |
| ISO 9241-210:2019 | 対話型システムの人間中心設計 | 第 2 版、2019-07、33 | 179 | O |
| ISO 9241-303:2011 | 電子表示装置の画質の要求 | 第 2 版、2011-11、43 | 181 | O |
| ISO/IEC 40500:2025 | WCAG 2.2。改訂中で、国際規格案（DIS）は投票を完了した | 第 2 版、2025-09、72 | 価格の欄は 0 | O |
| WCAG 2.2 | W3C 勧告 | 2024-12-12 | 無料 | W |
| ISO/CIE 11664-1:2019 | CIE の標準観測者。改訂予定 | 第 1 版、2019-06、34 | 159 | O |
| ISO/CIE 11664-6:2022 | CIEDE2000 の色差の式 | 第 2 版、2022-08、7 | 67 | O |
| CIE 015:2018 | 測色（第 4 版） | 2018、111 | 確認できず | なし |
| IEC 61966-2-1:1999 | sRGB の色空間 | 1.0、1999-10-18、51 | 210 | なし |
| ISO 3864-1:2011 | 安全標識と安全マーキングのデザイン原則 | 第 2 版、2011-04、17 | 100 | O |
| ISO 3864-2:2016 | 製品の安全ラベル | 第 2 版、2016-12、19 | 135 | O |
| ISO 3864-3:2024 | 安全標識の図記号のデザイン原則 | 第 3 版、2024-05、26 | 135 | O |
| ISO 3864-4:2011 | 安全色の測色と測光の性質 | 第 1 版、2011-03、23 | 135 | O |
| ISO 7010:2019 | 登録された安全標識。追補 1〜11 がある。改訂中 | 第 3 版、2019-07、298 | 227（追補 11 は 18） | O |
| ISO 22727:2007 | 案内用図記号の作成とデザイン。改訂予定 | 第 1 版、2007-11、25 | 135 | O |
| ISO/IEC 11581-10:2010 | UI（ユーザーインターフェース）のアイコンの全般的な指針 | 第 1 版、2010-12、22 | 135 | O |
| ISO/IEC Guide 71:2014 | 規格でアクセシビリティーを扱う指針。見直し中 | 第 2 版、2014-12、48 | 181 | W |
| ISO 24500:2010 | 消費生活製品の報知音 | 第 1 版、2010-10、7 | 67 | O |
| ISO 24501:2010 | 報知音の音圧レベル | 第 1 版、2010-12、21 | 135 | O |
| ISO 24502:2010 | 年齢を考慮した輝度コントラスト | 第 1 版、2010-12、10 | 67 | O |
| ISO 24503:2011 | 触覚の点と線 | 第 1 版、2011-02、5 | 44 | O |
| ISO 24504:2014 | 音声案内の音圧レベル | 第 1 版、2014-08、21 | 135 | O |
| ISO 24505-1:2025 | 年齢を考慮した色の組合せ | 第 1 版、2025-09、34 | 159 | O |
| ISO 24505-2:2025 | 1 型と 2 型の二色覚とロービジョンの人のための色の組合せ | 第 1 版、2025-10、27 | 159 | O |
| ISO 226:2023 | 等ラウドネスレベル曲線 | 第 3 版、2023-03、20 | 135 | O |
| ISO 7731:2003 | 公共と作業の場の、危険を知らせる聴覚の信号 | 第 2 版、2003-11、17 | 100 | O |
| IEC 60601-1-8:2006+AMD1+AMD2 | 医用電気機器の警報システム | 2.2、2020-07-23、254 | 1,550 | なし |
| ITU-R BS.1770-5 | ラウドネスと true-peak の算法 | 2023-11、32 | PDF をログインなしで取得できた | W |
| EBU R 128 | ラウドネスの正規化と最大レベル | 5.0、2023-11 | PDF をログインなしで取得できた | W |

全文が無料の資料は、次の 4 本である。

- WCAG 2.2
- ISO/IEC Guide 71
- ITU-R BS.1770-5
- EBU R 128

まとめると、9241 の 6 本は CHF 100〜181、色と安全標識と高齢者の規格は CHF 44〜227 である。

- 要旨と書誌を参照したもの：iso.org にある各 ISO 規格のページ、IEC の Webstore の 2 ページ、[CIE 015:2018](https://cie.co.at/publications/colorimetry-4th-edition)、[EBU R 128 のページ](https://tech.ebu.ch/publications/r128)

### 規格の内容を LLM に使用する条件

ISO の規格は、[決定 1](../decisions.md) で $\pi(s) = \text{可}$ である。IEC と JIS の規格は、決定 3 で、利用規約を調査せずに今の WAISO と同じに使用する。W3C のドキュメントのライセンス（2023 年版）は、複製と配布をどの目的でも許し、改変と派生物を作成する権利を例外の項目に限って与える。BS.1770-5 は、ITU の書面の許可なしに、どの部分の複製も禁じる。EBU、CIE、DTCG の条件は確認していない。

- 本文を参照したもの：[W3C のドキュメントのライセンス](https://www.w3.org/copyright/document-license-2023/)、[ITU-R BS.1770-5](https://www.itu.int/rec/R-REC-BS.1770)（ii ページ）

## プログラムで判定できる量

### コントラスト比、文字の間隔、的の大きさ

WCAG 2.2 は、sRGB の各成分 $c \in \{R, G, B\}$ を 0〜1 にした値 $c_{\mathrm{sRGB}}$ から相対輝度 $L$ を求め、二つの色のコントラスト比 $\kappa$ を規定する。

```math
c = \begin{cases} c_{\mathrm{sRGB}} / 12.92 & c_{\mathrm{sRGB}} \le 0.04045 \\ \bigl((c_{\mathrm{sRGB}} + 0.055)/1.055\bigr)^{2.4} & \text{それ以外} \end{cases}, \qquad
L = 0.2126 R + 0.7152 G + 0.0722 B, \qquad
\kappa = \frac{L_1 + 0.05}{L_2 + 0.05}
```

$L_1$ は 2 色のうち明るい色の相対輝度、$L_2$ は暗い色の相対輝度である。しきい値 0.04045 は、2021 年 5 月より前は 0.03928 であった。

| 達成基準 | 量 | しきい値 | axe-core の規則 |
|---|---|---|---|
| 1.4.3（AA） | 文字と背景の $\kappa$ | 4.5 以上。例外の項がある | color-contrast |
| 1.4.6（AAA） | 文字と背景の $\kappa$ | 7 以上 | color-contrast-enhanced |
| 1.4.11（AA） | 部品と図形と隣の色の $\kappa$ | 3 以上 | なし |
| 1.4.12（AA） | 行の高さ、段落の後の間隔、字間、語間 | 文字の大きさの 1.5、2、0.12、0.16 倍まで広げられる | avoid-inline-spacing |
| 2.5.8（AA） | ポインターの的の大きさ | 24 × 24 CSS px 以上。例外の項がある | target-size |

大きな文字は、18 ポイント以上か、14 ポイント以上の太字である。中国語、日本語、韓国語（CJK）のフォントでは、大きな文字の目安に、各言語の拡大文字の最小の大きさと、その次に大きい標準の大きさを使用する。

axe-core（MPL-2.0）は、表の右の列の規則でテストする。どの規則も、結果の種類に failure と needs review を有する。needs review は、[決定 11](../decisions.md) の判定の値「人の確認」に該当する（仮説）。

### 色差：CIEDE2000

ISO/CIE 11664-6:2022 は、ISO/CIE 11664-4 の CIELAB の値から CIEDE2000 で色差を計算する方法を規定する。この規格の対象は、反射か透過の物体の色である。ディスプレーの色も、物体の色に似せて表示するときは対象に入る。式は Sharma ら（2005）の式（1）〜（21）で確認した。$\bar{C}'$、$\bar{h}'$ は 2 色の平均である。

```math
\Delta E_{00} = \sqrt{\left(\frac{\Delta L'}{k_L S_L}\right)^2 + \left(\frac{\Delta C'}{k_C S_C}\right)^2 + \left(\frac{\Delta H'}{k_H S_H}\right)^2 + R_T \frac{\Delta C'}{k_C S_C} \frac{\Delta H'}{k_H S_H}}
```

```math
S_L = 1 + \frac{0.015(\bar{L}' - 50)^2}{\sqrt{20 + (\bar{L}' - 50)^2}}, \quad S_C = 1 + 0.045\bar{C}', \quad S_H = 1 + 0.015\bar{C}' T, \quad R_T = -\sin(2\Delta\theta) R_C
```

$T$ は、$\bar{h}'$ の 4 個の余弦の和である。ほかの 2 項は、$\Delta\theta = 30 \exp\{-[(\bar{h}' - 275°)/25]^2\}$ と $R_C = 2\sqrt{\bar{C}'^7 / (\bar{C}'^7 + 25^7)}$ である。colour-science（BSD-3-Clause）の delta_E_CIE2000 で計算できる。$\Delta E_{00}$ のしきい値は、参照した資料にない。

### ラウドネスと true-peak

ITU-R BS.1770-5 は、チャンネル $i$ の信号に K 特性の重みを付け、ブロック $j$ ごとに平均二乗 $z_{ij}$ を求める。ブロックは長さ 400 ms で、隣のブロックと 75 % 重なる。ラウドネス $l_j$ を求めた後、2 段のゲートで計算に使用するブロックを選択する。

```math
l_j = -0.691 + 10\log_{10}\sum_i G_i z_{ij}, \qquad
L_{KG} = -0.691 + 10\log_{10}\sum_i G_i \frac{1}{|J_g|}\sum_{j \in J_g} z_{ij}, \qquad
J_g = \{\, j : l_j > \Gamma_r,\ l_j > \Gamma_a \,\}
```

$\Gamma_a$ は −70 LKFS である。$\Gamma_r$ は、$\Gamma_a$ を通したブロックのラウドネスより 10 dB 低い値である。$G_i$ は左、右、中央で 1.0、サラウンドで 1.41 である。EBU R 128（2023）は、次の値を推奨する。

| 量 | 値 |
|---|---|
| 番組ラウドネスの目標 | −23.0 LUFS。生放送のように目標に合わせにくいときは ±1.0 LU |
| 品質管理での測定の誤差 | ±0.2 LU |
| true-peak の最大 | −1 dBTP。測定の誤差は ±0.3 dB |

pyloudnorm（MIT）と libebur128（MIT）でラウドネスを計算できる。

まとめると、CIEDE2000 を除く五つの量は、式と既定のしきい値が公開の資料にあり、$\eta(q) = P$ の規則にできる。CIEDE2000 の規則では、資料に式だけがあるので、$\theta_q$ を別に決定する。

- 本文を参照したもの：[WCAG 2.2](https://www.w3.org/TR/WCAG22/)、[ITU-R BS.1770-5](https://www.itu.int/dms_pubrec/itu-r/rec/bs/R-REC-BS.1770-5-202311-I!!PDF-E.pdf)、[EBU R 128](https://tech.ebu.ch/files/live/sites/tech/files/shared/r/r128.pdf)、[Sharma ら 2005](https://hajim.rochester.edu/ece/sites/gsharma/ciede2000/ciede2000noteCRNA.pdf)
- 本文の一部を参照したもの：[axe-core の規則の一覧](https://github.com/dequelabs/axe-core/blob/develop/doc/rule-descriptions.md)、[colour-science のドキュメント](https://colour.readthedocs.io/en/latest/colour.difference.html)

## 人間か LLM が判断する量

### 計算した測度と人の評定

| 研究 | 設定 | 人の評定との一致 |
|---|---|---|
| Ngo ら | レイアウトの 14 の測度（バランス、均衡、対称など）。総合の測度は重み付きの和 $OM = \sum_i a_i M_i$ | 測度の定義と重みの選択の方法を述べる。人の評定と比べた結果は、このページで確認できなかった |
| Zheng ら（Reinecke ら 2013 の要約） | 22 人が 30 のページを 150 ms 閲覧して評定 | 対称とバランスは評定と相関し、均衡は相関しなかった |
| Reinecke ら 2013 | 548 人が 450 のサイトを評定 | 色彩の豊かさのモデル $R^2 = .78$（$r = .88$）、視覚の複雑さ $R^2 = .65$。年齢と学歴と合わせ、500 ms 閲覧した後の魅力の評定について、分散の 48 % を説明 |
| O'Donovan ら 2011 | 5 色の配色。Kuler の 104,426 個と 327,381 の評定、Amazon Mechanical Turk（MTurk）では 1 配色を 40 人が 1〜5 で評定 | 平均絶対誤差は、全体の平均で予測すると MTurk で 0.267、LASSO の回帰で 0.179 |

### VLM と人の評定

| 研究 | 設定 | 一致 |
|---|---|---|
| Luera ら 2025 | 30 の UI、9,296 の回答、7 段階。美しさの心地よさの項目 | Pearson の $r$：Claude 3.5 Sonnet 0.62、GPT-4o 0.21（$p = 0.335$）、Llama 3.2 0.51。対の選好の正解率 68.53 %、64.03 %、52.47 % |
| UIClip（Wu ら 2024） | デザイナー 12 人の対の評定、試験は 201 対 | 対の正解率は UIClip 75.12 %、GPT-4V 51.58 %、LLaVA 54.59 %。デザイナー同士の $\alpha = 0.37$（10 対） |
| UICrit（Duan ら 2024） | 983 画面、3,059 の講評、デザイナー 7 人 | 講評の質は LLM の zero-shot 0.31、few-shot 0.48、人 0.75。専門家 6 人の評定の Fleiss の $\kappa$ は 0.29 |
| Q-Align（Wu ら 2023） | 写真の美しさのデータセット AVA（Aesthetic Visual Analysis）。学習は 236,000 枚 | Spearman の順位相関 0.822、Pearson の相関 0.817 |

### 判定者の置き方

compliance-checking.md の判定者 $\eta \in \{P, L, H\}$ を、人の評定との一致で決定する（仮説）。$a(X, H)$ は判定者 $X$ と人の評定の一致、$a(H, H)$ は人同士の一致である。

```math
\eta(q) = \begin{cases}
P & q \text{ の式と } \theta_q \text{ が出典にある} \\
L & a(L, H) \ge a(H, H) \text{ を、同じデータと同じ指標で確認した} \\
H & \text{それ以外}
\end{cases}
```

二つの表の研究は、データと指標が研究ごとに違う。美しさ、分かりやすさ、色の調和の規則は、$H$ に置く。LLM がこれらの規則を判定した所見は、懸念事項に分類する（仮説）。色彩の豊かさと複雑さの測度は、判定の値を出力しない。測定した値は、証拠 $\mathrm{ev}$ として所見に添える。

まとめると、計算した測度は魅力の評定の分散の一部を説明した。VLM の一致は、モデルによって $r = 0.21$〜$0.62$ であった。デザイナー同士の一致も $\alpha = 0.37$ と低い。

- 本文を参照したもの：[Reinecke ら 2013](https://kgajos.seas.harvard.edu/papers/reinecke13aesthetics.pdf)、[O'Donovan ら 2011](https://www.dgp.toronto.edu/~donovan/color/colorcomp.pdf)、[Luera ら 2025](https://arxiv.org/html/2510.08783v1)、[UIClip](https://arxiv.org/html/2404.12500v1)、[UICrit](https://arxiv.org/html/2407.08850v3)
- 本文の一部を参照したもの：[Ngo ら](https://www.mi.sanu.ac.rs/vismath/ngo/index.html)（式は画像で参照できなかった。）、[Q-Align](https://arxiv.org/html/2312.17090)（表 6）

## 成果物の形と検査

| 形式 | 規格の状態 | 計算できる量 |
|---|---|---|
| デザイントークン（.tokens、.tokens.json） | DTCG の Format Module 2025.10。最終の Community Group Report（2025-10-28） | スキーマの検査、トークンの対の $\kappa$ と $\Delta E_{00}$ |
| SVG | SVG 2 は勧告候補（2026-10-06） | 塗りの色の対の $\kappa$（仮説） |
| CSS と画面（HTML） | WCAG 2.2 | axe-core の 4 規則 |
| 画像（PNG など） | なし | 色彩の豊かさ、複雑さの測度 |
| 音声（WAV など） | BS.1770-5、EBU R 128 | ラウドネス、true-peak |

DTCG の形式では、トークンは、名前と $value を必ず有する。$type は、親のグループか参照先から決定してもよい。型は次の 13 個である。

- 基本の型：color、dimension、fontFamily、fontWeight、duration、cubicBezier、number
- 複合の型：strokeStyle、border、transition、shadow、gradient、typography

色の値は、colorSpace と components を必ず有する。colorSpace の値は、srgb、oklch、display-p3 など 14 個ある。メディア型は application/design-tokens+json である。

- 本文を参照したもの：[DTCG の Format Module](https://www.designtokens.org/tr/2025.10/format/)、[Color Module](https://www.designtokens.org/tr/2025.10/color/)
- 要旨を参照したもの：[SVG 2](https://www.w3.org/TR/SVG2/)

## プロファイル $\Pi_{\text{Design}}$ の候補

上の結果から、次の組を候補にする（仮説）。

```math
\begin{aligned}
\mathrm{Fmt}_{\text{Design}} &= \{\texttt{.tokens.json},\ \texttt{.svg},\ \texttt{.css},\ \texttt{.html},\ \texttt{.png},\ \texttt{.wav},\ \texttt{.qmd}\} \\
Y_{\text{Design}} &= \{\text{トークン},\ \text{ベクター画像},\ \text{スタイルシート},\ \text{画面},\ \text{ラスター画像},\ \text{音声},\ \text{評価の報告書}\} \\
K'_{\text{Design}} &= \{\psi_{\kappa},\ \psi_{\text{spacing}},\ \psi_{\text{target}},\ \psi_{\Delta E_{00}},\ \psi_{L_{KG}},\ \psi_{\text{TP}},\ \psi_{\text{DTCG}}\}
\end{aligned}
```

| $\Theta^{0}_{\text{Design}}$ の要素 | 既定の値 | 出典 |
|---|---|---|
| $\theta_{\kappa}$（文字と背景の AA、AAA、文字以外と隣の色） | 4.5、7、3 | WCAG 2.2 の 1.4.3、1.4.6、1.4.11 |
| $\theta_{\text{spacing}}$ | 1.5、2、0.12、0.16 | 1.4.12 |
| $\theta_{\text{target}}$ | 24 CSS px | 2.5.8 |
| $\theta_{L}$ | $\lvert L_{KG} + 23.0 \rvert \le 1.0$ LU | EBU R 128 の h） |
| $\theta_{\text{TP}}$ | −1 dBTP | EBU R 128 の m） |
| $\theta_{\Delta E_{00}}$ | 出典で定まらない | なし |

工程 $\Phi_{\text{Design}}$ の候補は、[決定 14](../decisions.md) と同じ ECSS のレビューの列に、ISO 9241-210:2019 が箇条 7 で規定する四つの活動を適用した形である（仮説）。箇条名は、ドイツ規格協会（DIN）が公開した目次で確認した。

| レビュー | 完了する活動（ISO 9241-210 の箇条） | 成果物 $\Delta_{\text{Design}}$ の例 |
|---|---|---|
| SRR | 7.2 利用の状況の理解と明示、7.3 ユーザーの要求の明示 | 利用の状況の記述、ユーザーの要求 |
| PDR | 7.4 設計の解の作成（構想） | トークンの初版、画面の試作 |
| CDR | 7.4 の解を具体化し、7.5 の評価で修正する | トークン、SVG、CSS、音声 |
| QR、AR、ORR | 7.5 設計の評価 | 評価の報告書（$K'$ の結果と人の評定） |

ISO 9241-210 の 5.5 は、工程を繰り返す原則を挙げる。CDR の後に評価の結果で 7.2〜7.4 に戻るとき、どのレビューを再実行するかはユーザーが決定する。

## 要件との対応

| 要件の項目 | 一般化した問題 | その問題を扱った研究の結果 |
|---|---|---|
| 作成するもの（感覚と認知） | 量 $x(\delta)$ と $\theta_q$ で $z_q(\delta)$ を出力する | 五つの量の式としきい値と、CIEDE2000 の式を確認した |
| 作成するもの（美意識） | $\eta(q)$ を人の評定との一致で決定する | VLM の $r$ は 0.21〜0.62、デザイナー同士の $\alpha$ は 0.37 |
| 規格 | $\mathcal{S}'_{\text{Design}}$ を版、価格、許諾で選択する | 32 本の版と、ISO と IEC の 28 本の価格を確認した。JIS は未確認 |
| 一般化 | $\Pi_{\text{Design}}$ を $\Pi_{\text{CAD}}$ と同じ形で記載する | 7 個の形式、7 個の検査、ECSS の列と 9241-210 の活動の対応を候補にした |

## これから確認する点

| 確認する点 | 手掛かり | 今分かっている範囲 |
|---|---|---|
| 対応する JIS と対応の種類は何か | JSA Webdesk、JISC。検索結果には JIS X 8341-3:2016、Z 8530、Z 8781-6:2017、Z 9101:2018、S 0033:2006 の名前が出た | 2026-11-24 には JSA に接続できなかった。JISC は HTTP 502 を返した |
| W3C、ITU、EBU、CIE、DTCG の資料の $\pi(s)$ をどうするか | 各団体の利用規約 | W3C は複製と配布を許す。ITU は書面の許可を求める |
| $\Delta E_{00}$ のしきい値 $\theta_q$ をどこから取るか | CIE の技術報告、ISO/CIE 11664-6 の本文 | 参照した資料に値はない |
| ISO 24502、24505-1、3864-4、7731、226 と IEC 60601-1-8 の式と値を、どう入手するか | OBP は同意を求めてから開く | 要旨だけを参照した |
| LLM に美しさを判定させるときの、一致の指標と下限 | Luera ら、UIClip のデータ | 研究ごとに指標が違う |
