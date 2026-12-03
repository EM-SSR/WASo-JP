# 言語以外のモデルと従来型以外のニューラルネットワークの規格と評価の方法（調査の報告）

結論を先に記載する。ISO/IEC TS 4213 は、分類の 6 個の指標を式として規定する。参照した ISO の規格の箇条には、合否の数値のしきい値がない。モデルの形式 ONNX、NIR、NNEF には、構文をテストするツールがある。結論の全ては、節「結論」に列挙した。

このトピックは、WAISO-Auth の要件のうち、次の 3 項目に関わる。

- **作成するもの**：waiso-for-neuralware は、AI の安全管理と性能評価をする。[決定 47](../decisions.md) は、ニューラルウェアの範囲に、言語以外のモデルと、従来型以外のニューラルネットワークを含める。
- **規格**：この調査は、その範囲の規格の候補を挙げる。使用する規格はユーザーが決定する。
- **一般化**：ニューラルウェアのプロファイル $\Pi_{\text{NW}}$ の $\mathrm{Fmt}$、$Y$、$K'$ に、この範囲の候補を追加する（[formalization/tree.md](../formalization/tree.md)）。

出典の記録は [neuralware-models-evidence.md](evidence/neuralware-models-evidence.md) にある。このトピックは、WAISO の調査とは重ならない。WAISO-Auth の調査では、[neuralware-standards.md](neuralware-standards.md) が重なる。その調査が扱った規格と量は、ここでは繰り返さない。版、価格、状態は、全て 2026-11-24 に発行元の公式ページで確認した。

## 範囲

このドキュメントは、次の事項の調査の結果を記載する。

- 画像、音声、時系列、制御のモデルと、自動車の知覚の AI の規格
- スパイキングニューラルネットワーク（SNN）、ニューロモーフィックなハードウェア、低精度の演算、アナログのインメモリー計算の規格とベンチマーク
- モデルの交換の形式と、その検査のツール
- $\Pi_{\text{NW}}$ に追加する候補

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [neuralware-models-evidence.md](evidence/neuralware-models-evidence.md) | 出典の記録と経緯 |
| [neuralware-standards.md](neuralware-standards.md) | AI の管理、安全、性能評価の規格と、$\Pi_{\text{NW}}$ の候補 |
| [../decisions.md](../decisions.md) | ユーザーの決定。決定 36、42、47 を使用する |
| [../formalization/tree.md](../formalization/tree.md) | プロファイル $\Pi_d$ の定義 |
| [method.md](method.md) | 調査の指示 |

## 略語

| 略語 | 元の用語 |
|---|---|
| SNN | Spiking Neural Network（スパイキングニューラルネットワーク） |
| SOTIF | Safety Of The Intended Functionality（意図した機能の安全性） |
| ONNX | Open Neural Network Exchange |
| NNEF | Neural Network Exchange Format。Khronos Group の形式 |
| NIR | Neuromorphic Intermediate Representation |
| SQNR | Signal-to-Quantization-Noise Ratio（信号対量子化雑音比） |
| AIMC | Analog In-Memory Computing（アナログのインメモリー計算） |
| MAC、AC | Multiply-Accumulate（積和）、Accumulate（加算） |
| OBP | ISO の Online Browsing Platform（試し読みのサイト） |
| ISO | International Organization for Standardization（国際標準化機構） |
| IEC | International Electrotechnical Commission（国際電気標準会議） |
| IEEE | Institute of Electrical and Electronics Engineers（米国電気電子学会） |
| JIS | Japanese Industrial Standards（日本産業規格）|
| JSA | Japanese Standards Association（日本規格協会） |
| TS、TR、PAS | ISO と IEC のドキュメントの種類。Technical Specification（技術仕様書）、Technical Report（技術報告書）、Publicly Available Specification（公開仕様書） |
| WD、DIS | Working Draft（作業原案）、Draft International Standard（国際規格案） |
| PAR | Project Authorization Request。IEEE が規格を作成するときの作成の承認 |
| FP32、FP16 | 32 ビットと 16 ビットの浮動小数点数 |
| IR | Intermediate Representation（中間表現） |
| HDF5 | Hierarchical Data Format version 5。階層を有するデータのファイルの形式 |
| IF、LIF、CuBa-LIF | Integrate-and-Fire、Leaky Integrate-and-Fire、Current-Based LIF。スパイキングニューロンのモデル |

## 結論

出典で確認した結論は、次の五つである。

1. この範囲の ISO と ISO/IEC の 8 本について、JSA の検索では対応する JIS が見付からなかった。ISO 21448 と ISO/PAS 8800 には、英語と日本語の対訳版がある。
2. ISO/IEC TS 4213 は、分類の 6 個の指標を、箇条 3 の注記で式として規定する。この箇条は OBP で無料で参照できる。改訂版の DIS 4213 は、回帰、クラスタリング、推薦に範囲を広げる。
3. この調査で参照した ISO の規格の箇条には、合否の数値のしきい値がない。数値の目標を規定するのは、MLPerf Inference の規則である。この規則は、品質の目標を、FP32 か FP16 の参照モデルの値に対する比で規定する。比の例は、画像分類の ResNet50-v1.5 で 99 %、3D 物体検出の PointPainting で 99.9 % である。
4. NeuroBench は、SNN の計算量を 4 個の量で規定する。推論ごとのエネルギーは、実機で測定する。
5. ONNX と NIR には、構文と型をテストするツールがある。NNEF には、構文をテストするツールがある。NIR は、連続時間の動的システムとして SNN を記述し、HDF5 のファイルに保存する。

## 規格と資料の一覧

ISO の価格は英語版 PDF の価格で、単位はスイスフラン（CHF）である。JSA の価格は、英語版の税込みの価格である。状態の列は、ISO の段階のコードである。

- 20.00：作業項目の登録
- 40.60：DIS の投票の終了
- 50.00：最終案の登録
- 60.60：発行済み
- 90.92：改訂の決定

| 規格 | 版 | ページ | CHF | JSA（円） | 状態と次の版 |
|---|---|---:|---:|---:|---|
| ISO/IEC TS 4213 | 2022 | 33 | 159 | 34,980 | 90.92。DIS 4213（61 ページ）は 40.60 |
| ISO/IEC TS 25058 | 2024 | 20 | 135 | 29,700 | 90.92。第 2 版は 20.00 |
| ISO/IEC TR 24372 | 2021 | 32 | 159 | 34,980 | 60.60 |
| ISO/IEC TR 17903 | 2024 | 25 | 135 | 29,700 | 60.60 |
| ISO/IEC TR 20226 | 2025 | 61 | 204 | 44,880 | 60.60 |
| ISO/IEC 24029-3 | 案 | なし | なし | なし | 50.00（統計的な方法） |
| ISO 21448 | 2022 | 181 | 227 | 49,940 | 90.92。第 2 版は WD |
| ISO/PAS 8800 | 2024 | 172 | 227 | 49,940 | 60.60 |

JSA は、ISO 21448 と ISO/PAS 8800 の対訳版を、どちらも 85,327 円で売る。JSA で表の規格番号を検索すると、対応する JIS は 0 件であった。ISO 以外の資料は、次のとおりである。

| 資料 | 版と状態 | 無料の範囲 |
|---|---|---|
| IEEE 3129（画像認識の頑健性の試験） | 2023-06-02 発行。Active Standard | 範囲だけ。価格はページに表示がない |
| IEEE P3109（機械学習の算術の形式） | Active PAR。PAR の承認は 2023-02-15 | 作業部会の中間報告と論文 |
| NNEF | 1.0.5（2022-02-16）。2.0 を作成中 | 全文 |
| ONNX | 1.23.2。IR の版 14、opset（演算子の集合の版）28 | 全文 |
| NIR | v1.0.8 | 全文 |
| MLPerf Inference の規則 | 2026-08-20 の版 | 全文 |

OBP は、箇条 1〜3 と参考文献を無料で表示する。ISO/IEC TS 25058 は、序文で、正確な測定方法としきい値を示さないと記載する。ISO/PAS 8800 は、ISO 26262 の群と ISO 21448 を AI の要素に合わせて変え、広げる。ISO 21448 の箇条 3 は、受容基準（3.1）と妥当性確認の目標（3.33）を規定する。受容基準の例は「X km に 1 回の事故」で、目標の例は「Y 時間の耐久走行で危険な挙動がない」である。

まとめると、表の発行済みの 7 本は、2021〜2025 年に出た。3 本が改訂の段階にあり、24029-3 は案の段階にある。JIS はない。数値の目標は、規格の外のベンチマークの規則にある。

- 本文の一部を参照したもの：OBP の ISO/IEC TS 4213、TS 25058、TR 24372、TR 17903、ISO 21448、ISO/PAS 8800（箇条 1〜3 と目次）
- 本文を参照したもの：ISO と JSA の各規格のページ、IEEE の 2 個のページ、Khronos の NNEF のページ、MLPerf Inference の規則

## 分類の性能と品質の目標

ISO/IEC TS 4213 の箇条 3.2 は、真陽性 $T_{\mathrm{P}}$、真陰性 $T_{\mathrm{N}}$、偽陽性 $F_{\mathrm{P}}$、偽陰性 $F_{\mathrm{N}}$ から、次の 6 個の指標を規定する（3.2.6、3.2.8〜3.2.12）。

```math
a = \frac{T_{\mathrm{P}} + T_{\mathrm{N}}}{T_{\mathrm{P}} + F_{\mathrm{P}} + T_{\mathrm{N}} + F_{\mathrm{N}}}, \quad
F_1 = \frac{2T_{\mathrm{P}}}{2T_{\mathrm{P}} + F_{\mathrm{P}} + F_{\mathrm{N}}}, \quad
p = \frac{T_{\mathrm{P}}}{T_{\mathrm{P}} + F_{\mathrm{P}}}, \quad
r = \frac{T_{\mathrm{P}}}{T_{\mathrm{P}} + F_{\mathrm{N}}}, \quad
s = \frac{T_{\mathrm{N}}}{T_{\mathrm{N}} + F_{\mathrm{P}}}, \quad
F_{\mathrm{P,R}} = \frac{F_{\mathrm{P}}}{F_{\mathrm{P}} + T_{\mathrm{N}}}
```

記号の意味は、次のとおりである。

- $a$：正解率
- $F_1$：F1 スコア
- $p$：適合率
- $r$：再現率
- $s$：特異度
- $F_{\mathrm{P,R}}$：偽陽性率

箇条 6 は、分類の種類ごとの指標と、計算量を扱う。分類の種類は、二値、多クラス、多ラベルの 3 個である。箇条 7 は、6 個の有意性の検定を扱う。例は、対応のある t 検定と分散分析である。箇条 6 と 7 の本文は、OBP の範囲の外にある。

MLPerf Inference の規則は、Closed の部門で、量子化した提出が満たす品質の目標を規定する。この部門は、量子化の校正を認める。再訓練は認めない。値が高いほど品質が良い量 $Q$ について、目標は次の形になる。

```math
\hat Q \ \ge\ \alpha \cdot Q_{\mathrm{ref}}, \qquad \alpha \in \{0.95,\ 0.97,\ 0.99,\ 0.999\}
```

$Q_{\mathrm{ref}}$ は、FP32 か FP16 の参照モデルの値である。$\alpha$ は、規則が課題ごとに規定する。例えば、Edge（データセンターの外の機器）の画像分類（ResNet50-v1.5）では、FP32 の参照の正解率は 76.46 % で、$\alpha$ は 0.99 である。物体検出（YOLO11l）には、95 % と 99 % の 2 個の目標がある。規則は、量子化の方法の公開と、規定された校正のデータだけの使用を求める。

まとめると、分類の指標の式は ISO/IEC TS 4213 から取れる。しきい値は、規格からは取れない。参照モデルに対する比の形の目標は、MLPerf の規則から取れる。

- 本文の一部を参照したもの：OBP の ISO/IEC TS 4213 と TS 25058
- 本文を参照したもの：MLPerf Inference の規則（inference_rules.adoc）

## 量子化、低精度の演算、アナログの計算

ONNX の QuantizeLinear（opset 28）は、入力 $x$ を、スケール $\lambda$ とゼロ点 $\zeta$ で、整数か低精度の浮動小数点数に写す。丸めは、偶数への丸めである。int8 の飽和の範囲は、$[-128,\ 127]$ である。

```math
y = \mathrm{sat}\!\left(\mathrm{round}(x / \lambda) + \zeta\right)
```

出力の型は、次のとおりである。

- 符号付きの整数：int2、int4、int8、int16
- 符号なしの整数：uint2、uint4、uint8、uint16
- 低精度の浮動小数点数：float8 の 4 種、float6 の 2 種、float4e2m1

PyTorch の数値のスイート（torch.ao.ns）は、浮動小数点の出力 $x$ と量子化した出力 $y$ を、次の量で比べる。

```math
\mathrm{SQNR}(x, y) = 20 \log_{10} \frac{\lVert x \rVert_2}{\lVert x - y \rVert_2}, \qquad
e_{\mathrm{L2}}(x, y) = \sqrt{\frac{\sum (x - y)^2}{\sum x^2}}
```

IEEE P3109 の案は、次の 4 個のパラメーターで形式を規定する。

- ビット幅 $K$
- 精度 $P$（暗黙の先頭のビットを含む仮数部のビット数）
- 符号の有無
- 無限大の有無

符号付きの形式の条件は、$K \ge 3$ と $1 \le P < K$ である。符号付きの形式では、指数のバイアスが $2^{K-P-1}$ になる。符号なしの形式のバイアスは $2^{K-P}$ である。NaN（Not a Number。数でない値）は 1 個だけである。その NaN は、IEEE 754 で $-0$ を表すビット列で表す。

Rasch ら 2023 は、AIMC の精度を、FP32 の誤差 $\varepsilon^{\mathrm{FP}}$ と、無作為に当て推量をしたときの誤差 $\varepsilon^{\mathrm{chance}}$ で正規化した（論文の式 1）。$\varepsilon^{1h}$ は、書き込みの 1 時間後の誤差である。

```math
A^{1h} = 1 - \frac{\varepsilon^{1h} - \varepsilon^{\mathrm{FP}}}{\varepsilon^{\mathrm{chance}} - \varepsilon^{\mathrm{FP}}}
```

論文は、FP32 に対する精度の低下を 1 % 未満にすることを目標にした。この目標は、$A^{1h} > 99\,\%$ である。11 個の課題のうち 5 個が、ハードウェアを考えた訓練でこの目標に達した。

まとめると、量子化の写像と誤差の量には、式と実装がある。低精度の浮動小数点の形式の標準は、まだ案の段階である。アナログの計算の精度は、時間とともに変わる。そのため、評価の記録には、書き込みから評価までの時間が必要である（仮説）。

- 本文を参照したもの：ONNX の QuantizeLinear のページ、PyTorch の torch/ao/ns/fx/utils.py、[Fitzgibbon ら 2026](https://arxiv.org/abs/2606.04028)、[Rasch ら 2023](https://arxiv.org/abs/2302.08469)

## スパイクの数とエネルギーの指標

NeuroBench（Yik ら 2025）は、評価を 2 個のトラック（部門）に分類する。アルゴリズムのトラックは、ハードウェアによらない計算量を比べる。システムのトラックは、実機で実行の時間と電力を測定する。アルゴリズムのトラックは、計算量を、モデルだけで決定される静的な量と、実行で決定される量に分類する。

```math
\mathrm{FP} = \sum_{i} p_i + \sum_{j} q_j, \qquad
S_{\mathrm{conn}} = \frac{\sum_l m_l}{\sum_l n_l}, \qquad
S_{\mathrm{act}} = \frac{\sum_{l,t,i} z_{il,t}}{\sum_{l,t,i} N_{il,t}}
```

フットプリント $\mathrm{FP}$ は、モデルを表すメモリーの量である。この量は、パラメーター $p_i$ とバッファー $q_j$ のバイト数の和である。$S_{\mathrm{conn}}$ は、0 である重みの数 $m_l$ の和を、重みの総数 $n_l$ の和で割った値である。$S_{\mathrm{act}}$ は、0 である活性の数 $z_{il,t}$ の和を、ニューロンの数 $N_{il,t}$ の和で割った値である。スパイクも活性として計数する。

シナプスの演算の数は、Dense、Eff_MACs、Eff_ACs の 3 個に分かれる。実効の演算は、0 でない重みと 0 でない活性の積である。活性が $\{-1, 0, 1\}$ の値だけを取るとき、その演算は AC である。ほかの演算は MAC である。NeuroBench のハーネスは、0 でない重みと活性を 1 にしてフォワードパスを計算し、出力の和で実効の演算を計数する。次の式は、この手順を式にしたものである。$W$ は結合の層の重み、$x$ は入力である。$J_W$ と $J_x$ は、全ての成分が 1 の行列である。形は、それぞれ $W$、$x$ に等しい。

```math
\mathrm{SynOps}_{\mathrm{eff}} = \mathbf{1}^{\top} \bigl( \mathbb{1}[W \ne 0] \, \mathbb{1}[x \ne 0] \bigr), \qquad
\mathrm{SynOps}_{\mathrm{dense}} = \mathbf{1}^{\top} \bigl( J_W \, J_x \bigr)
```

この量には、ニューロンの状態の更新が入らない。NeuroBench は、アナログと連続時間の実行の測定の方法を、まだ規定していない。システムのトラックは、正しさのしきい値を課さない。MLPerf Inference は、しきい値を課す。

ISO/IEC TR 20226 は、AI システムが環境に与える影響を、ライフサイクル全体について扱い、指標の候補を挙げる。

まとめると、SNN の計算量の 4 個の量は、モデルと実行の記録から再計算できる。エネルギーは、実機で測定する値である。

- 本文を参照したもの：[Yik ら 2025](https://arxiv.org/abs/2304.04640)（arXiv の第 5 版）
- 本文の一部を参照したもの：ISO の TR 20226 のページ（要旨）

## 頑健性

Hendrycks と Dietterich 2019 は、ImageNet-C で、15 種の破損 $c$ を 5 段階の強さ $h$ で与えた。分類器 $f$ の上位 1 の誤差 $E^{f}_{h,c}$ を AlexNet の誤差で正規化し、破損の誤差 CE（Corruption Error）を規定した。

```math
\mathrm{CE}^{f}_{c} = \frac{\sum_{h=1}^{5} E^{f}_{h,c}}{\sum_{h=1}^{5} E^{\mathrm{AlexNet}}_{h,c}}, \qquad
\mathrm{Relative\ CE}^{f}_{c} = \frac{\sum_{h=1}^{5} \bigl(E^{f}_{h,c} - E^{f}_{\mathrm{clean}}\bigr)}{\sum_{h=1}^{5} \bigl(E^{\mathrm{AlexNet}}_{h,c} - E^{\mathrm{AlexNet}}_{\mathrm{clean}}\bigr)}
```

mCE（mean CE）は、15 個の $\mathrm{CE}^{f}_{c}$ の平均である。IEEE 3129 は、画像認識のサービスの頑健性を、よくある破損と敵対的な攻撃の指標で試験する。ISO/IEC 24029-3 は、統計的な方法で頑健性を評価する規格で、50.00 の段階にある。

まとめると、破損への頑健性は、基準の分類器に対する比で測定する。合否のしきい値は、出典にない。

- 本文を参照したもの：[Hendrycks と Dietterich 2019](https://arxiv.org/abs/1903.12261) の第 3 節、IEEE 3129 のページ（範囲）

## モデルの形式と検査

| 形式 | 保存の形 | テストのツール | テストすること |
|---|---|---|---|
| ONNX | protobuf の 1 ファイル | onnx.checker.check_model、onnx.shape_inference.infer_shapes | IR の版、opset_import、metadata_props の重複のキー。full_check は形状の推論も実行する |
| NNEF | graph.nnef とテンソルのバイナリーのファイル | NNEF-Tools のパーサーの validate.py | ドキュメントの構文。最初の誤りを出力して停止する |
| NIR | HDF5 のファイル（.nir） | nir.read(type_check=True)、validate_structure、check_types | 辺の端のノードの存在、辺の重複、ノードの入力と出力の型の一致 |

check_model は、2 GiB を超えるモデルを、ファイルの場所の文字列で受け取る。infer_shapes の strict_mode は、推論の誤りで例外を送出する。NIR は、11 個の基本の要素と 3 個の高次の要素（IF、LIF、CuBa-LIF）を有する。各要素は、連続時間のハイブリッドシステムである。NIR は、プラットフォームの間の差を補正せず、差を見えるようにする。Pedersen ら 2024 は、7 個のシミュレーターと 4 個のハードウェアで同じ SNN を実行した。畳み込みの SNN の正解率は、平均 97.7 %、標準偏差 0.9 % であった。

まとめると、3 個の形式は、どれもツールで構文をテストできる。ONNX と NIR は、型もテストできる。数値の一致は、形式のテストの外にある。数値の一致の確認には、同じ入力での出力の比較が必要である（仮説）。

- 本文を参照したもの：onnx の checker.py と shape_inference.py（v1.23.2）、NNEF-Tools の README、NIR の README と graph.py、[Pedersen ら 2024](https://arxiv.org/abs/2311.14641)

## ツール

ライセンスと最新版は、2026-11-24 に GitHub で確認した。

| ツール | 測定するもの | ライセンス | 最新版 |
|---|---|---|---|
| neurobench | フットプリント、スパース率、シナプスの演算 | Apache-2.0 | 2.4.0 |
| NIR | SNN の交換と型の検査 | BSD-3-Clause | v1.0.8 |
| onnx | ONNX の検査と形状の推論 | Apache-2.0 | v1.23.2 |
| NNEF-Tools | NNEF の構文の検査と変換 | Apache-2.0 | パーサー 1.0.10 |
| PyTorch | SQNR、正規化 L2 誤差 | BSD 形式 | v2.15.0 |
| snnTorch | SNN の訓練と NIR への出力 | MIT | v0.8.1 |
| mlcommons/inference | MLPerf の参照の実装と品質の確認 | Apache-2.0 | v5.1.1 |
| hendrycks/robustness | ImageNet-C の生成と評価 | Apache-2.0 | リリースなし |

## プロファイルの要素への対応

[neuralware-standards.md](neuralware-standards.md) の「プロファイルの要素への対応」の表に、次の候補を追加する。全て仮説である。

| 要素 | 追加する候補 | 根拠 |
|---|---|---|
| $\mathrm{Fmt}_{\text{NW}}$ | ONNX、NNEF、NIR のモデルのファイル | 「モデルの形式と検査」の節 |
| $Y_{\text{NW}}$ | モデルのファイル、分類の評価の記録（混同行列）、量子化の報告、NeuroBench の結果、破損への頑健性の報告 | 各節の量と、その入力の記録 |
| $K'_{\text{NW}}$ | 形式の検査 3 個、4213 の指標の再計算、SQNR、NeuroBench の 4 個の量、mCE、参照に対する比の目標 | 各節の式とツール |
| $\Theta^{0}_{\text{NW}}$ | 空のまま。$\alpha$ は成果物が評価の前に記載する | 決定 42、MLPerf の規則 |

形式の検査は、ツールの例外の有無で判定の値を決定する。

```math
z_{\mathrm{fmt}}(\delta) = \begin{cases}
\text{違反} & \mathrm{checker}_{\mathrm{Fmt}(\delta)}(\delta) \text{ が誤りを返す} \\
\text{合格} & \text{それ以外}
\end{cases}
```

参照に対する比の目標の検査は、[決定 42](../decisions.md) に従い、$\alpha_q$ を成果物から参照する。

```math
z_q(\delta) = \begin{cases}
\text{情報不足} & \alpha_q \text{ か } Q_{\mathrm{ref}} \text{ が } \delta \text{ にない} \\
\text{違反} & \hat Q(\delta) < \alpha_q \, Q_{\mathrm{ref}} \\
\text{合格} & \text{それ以外}
\end{cases}
```

## 要件との対応

| 要件の項目 | 一般化した問題 | その問題を扱った研究の結果 |
|---|---|---|
| 作成するもの（性能評価） | 言語以外のモデルの指標を、記録から再計算する | 4213 の 6 指標、mCE、SQNR、NeuroBench の 4 量に式がある |
| 作成するもの（安全管理） | 知覚の AI の受容基準を確認する | ISO 21448 は受容基準と妥当性確認の目標を規定する。数値は製品ごとに決定する |
| 規格 | 決定 47 の範囲の $\mathcal{S}'_{\text{NW}}$ を決定する | ISO の 8 本、IEEE の 2 本、形式の 3 個、ベンチマークの規則 2 個を確認した |
| 一般化（形式） | $\mathrm{Fmt}_{\text{NW}}$ にモデルのファイルを追加する | ONNX、NNEF、NIR に検査のツールがある |
| 一般化（しきい値） | 量子化と低精度の合否を決定する | MLPerf は参照に対する比（0.95、0.97、0.99、0.999）、Rasch らは $A^{1h} > 99\,\%$ を使用する |

## これから確認する点

この節の内容は、[neuralware-models-open-points.md](neuralware-models-open-points.md) にある。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-24 | 最初の版 |
| 2026-11-28 | 最後の節の題名を「これから確認する点」に修正した |
| 2026-11-30 | 構造の規則 F-1 の字数の最大値を超えたので、節「これから確認する点」を [neuralware-models-open-points.md](neuralware-models-open-points.md) に分割した。語彙を分野の標準の用語に修正した |
