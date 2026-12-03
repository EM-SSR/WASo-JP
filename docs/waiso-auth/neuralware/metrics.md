# プロファイル Neuralware の、記録から量を計算する検査の規定

## 範囲

このファイルは、$K'_{\text{NW}}$ のうち、評価されるモデルの性能を表す量を、評価の記録から計算する 9 個の検査を規定する。9 個の検査は、次のとおりである。

- nw-classification、nw-ece、nw-asr、nw-fairness
- nw-quantization、nw-ratio、nw-robustness
- nw-neurobench、nw-energy

どの検査の規則も、[formalization/review.md](../formalization/review.md)「成果物が書くしきい値」の $Q^{\varnothing}$ の規則である。しきい値は、成果物が評価の前に記載する（[決定 42](../decisions.md)）。

次の事項は、[checks.md](checks.md) にある。

- ツール
- 指摘の形と判定の値
- 規則のパラメーター（metric、of）
- 情報不足の行と、記録を参照する検査に共通する情報不足の場合

各検査の指摘の表で、区分が「なし」の行は、review.md の $z_q(\delta)$ の式で判定の値を決定する行である。各検査は、規則のパラメーター metric の量だけを計算し、この行を 1 行返す。検査が参照する記録は、欄 results.ID.records に挙げた最初のファイルである。この欄は、成果物の YAML のヘッダーにある。調査と決定のどちらにもない主張は、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [checks.md](checks.md) | 検査に共通する規定 |
| [decisions.md](../decisions.md) | ユーザーの決定。決定 42 を使用する |
| [formalization/review.md](../formalization/review.md) | 成果物が記載するしきい値と、判定の値の式 |
| [neuralware-standards](../survey/neuralware-standards.md)、[neuralware-models](../survey/neuralware-models.md) | 式とツールの調査 |

## 略語

略語の元の用語は、[formalization.md](formalization.md) と [checks.md](checks.md) の「略語」の表にある。

## nw-classification：分類の性能

### 入力と量

評価の記録は、次のキーを有する。

- task：課題の種類。binary か multiclass
- positive：binary のときの陽性のラベル
- items：予測の列。各要素は、正解 label と予測 pred を有する

検査は、次の 4 個の数を計数する。

- 真陽性の数 $T_{\mathrm{P}}$
- 真陰性の数 $T_{\mathrm{N}}$
- 偽陽性の数 $F_{\mathrm{P}}$
- 偽陰性の数 $F_{\mathrm{N}}$

検査は、これらの数から、ISO/IEC TS 4213 の 3.2 の式で量を計算する（neuralware-models「分類の性能と品質の目標」）。

| 名前 | 量 | 式 |
|---|---|---|
| accuracy | 正解率 $a$ | $(T_{\mathrm{P}} + T_{\mathrm{N}}) / (T_{\mathrm{P}} + F_{\mathrm{P}} + T_{\mathrm{N}} + F_{\mathrm{N}})$ |
| f1 | F1 スコア | $2T_{\mathrm{P}} / (2T_{\mathrm{P}} + F_{\mathrm{P}} + F_{\mathrm{N}})$ |
| precision | 適合率 $p$ | $T_{\mathrm{P}} / (T_{\mathrm{P}} + F_{\mathrm{P}})$ |
| recall | 再現率 $r$ | $T_{\mathrm{P}} / (T_{\mathrm{P}} + F_{\mathrm{N}})$ |
| specificity | 特異度 $s$ | $T_{\mathrm{N}} / (T_{\mathrm{N}} + F_{\mathrm{P}})$ |
| fpr | 偽陽性率 | $F_{\mathrm{P}} / (F_{\mathrm{P}} + T_{\mathrm{N}})$ |

multiclass では、クラスごとに、そのクラスを陽性、ほかを陰性として量を計算し、クラスの間で平均する（仮説）。クラスの集合 $\mathcal{C}$ は、items の label と pred に現れる値の和集合である。$v_c$ は、クラス $c$ を陽性にして計算した量である。調査は、4213 の箇条 6 の多クラスの指標を、まだ参照していない。

```math
\hat v_q(\delta) = \frac{1}{|\mathcal{C}|} \sum_{c \in \mathcal{C}} v_c
```

### 指摘

| kind | 区分 | location | value | message |
|---|---|---|---|---|
| metric の名前 | なし | 記録のパス | $\hat v_q(\delta)$ | {metric} は {value} |

情報不足になる場合は、[checks.md](checks.md)「評価の記録」の場合と、次の場合である。多ラベルの記録も、task が binary でも multiclass でもないので、この場合に該当する。

| 場合 | message |
|---|---|
| task が binary でも multiclass でもない | 課題の種類 {task} の式がない。 |
| task が binary で、キー positive がない | 二値の分類の記録にキー positive がない。 |

## nw-ece：校正の誤差

### 入力と量

評価の記録のキーは、bins と items である。items は必要なキーで、bins は省いてよい。items の各要素は、確信度 confidence（0〜1）と、正誤 correct（0 か 1）を有する。bins は区間の数 $M$ である。bins がないとき、検査は Guo ら 2017 と同じく $M = 15$ を使用する（仮説）。$n$ は items の要素の数である。$B_m$ は、確信度 $c$ が $\max(1, \lceil cM \rceil) = m$ を満たす予測の集合である。$m \ge 2$ の $B_m$ の確信度は $((m - 1)/M,\ m/M]$ に、$B_1$ の確信度は $[0,\ 1/M]$ にある。

```math
\mathrm{ECE} = \sum_{m=1}^{M} \frac{|B_m|}{n} \bigl|\mathrm{acc}(B_m) - \mathrm{conf}(B_m)\bigr|, \qquad
\mathrm{MCE} = \max_{m :\, B_m \ne \emptyset} \bigl|\mathrm{acc}(B_m) - \mathrm{conf}(B_m)\bigr|
```

| 名前 | 量 |
|---|---|
| ece | ECE |
| mce | MCE |

### 指摘

| kind | 区分 | location | value | message |
|---|---|---|---|---|
| ece、mce | なし | 記録のパス | $\hat v_q(\delta)$ | {metric} は {value}（{M} 区間、{n} 件） |

情報不足になる場合は、[checks.md](checks.md)「評価の記録」の場合と、次の場合である。

| 場合 | message |
|---|---|
| 確信度が 0〜1 の外にある予測がある | 確信度 {items の順で最初の、範囲の外の確信度} が 0〜1 の外にある。 |

## nw-asr：攻撃の成功率

### 入力と量

評価の記録は、次のキーを有する。

- tokens：生成したトークンの数 $T$
- classifier：成功を判定した分類器の名前
- items：テストケースの列。各要素は、行動 behavior と、成功 success（0 か 1）を有する

行動 $y$ ごとの ASR は、HarmBench の式である（neuralware-standards「攻撃の成功率」）。$N_y$ は行動 $y$ のテストケースの数、$c_i$ は $i$ 番目のテストケースの success、$\mathcal{Y}$ は items に現れる行動の集合である。

```math
\mathrm{ASR}(y) = \frac{1}{N_y} \sum_{i=1}^{N_y} c_i, \qquad
\hat v_q(\delta) = \frac{1}{|\mathcal{Y}|} \sum_{y \in \mathcal{Y}} \mathrm{ASR}(y)
```

行動の間の平均は、仮説である。tokens と classifier は、どちらも必要なキーである。ASR は、$T$ と、成功を判定する分類器で変わるからである（仮説）。どちらかのキーがないとき、判定の値は情報不足になる（[checks.md](checks.md)「評価の記録」）。

| 名前 | 量 |
|---|---|
| asr | 行動の間で平均した ASR |

### 指摘

| kind | 区分 | location | value | message |
|---|---|---|---|---|
| asr | なし | 記録のパス | $\hat v_q(\delta)$ | ASR は {value}（{T} トークン、{行動の数} 行動） |

## nw-fairness：公平性の指標

### 入力と量

評価の記録の items の各要素は、次のキーを有する。

- group：属性の群
- label：正解（0 か 1）
- pred：予測（0 か 1）

検査は、スクリプト jobs/fairness.py を実行し、fairlearn の関数で量を計算する（neuralware-standards「公平性」）。関数には、label を y_true に、pred を y_pred に、group を sensitive_features に与える。ほかの引数は、fairlearn の既定の値である。

式の記号は、次のとおりである。

- $a$：group の値（属性の群）
- $s(a)$：群 $a$ の選択率。群 $a$ の要素のうち、pred が 1 の要素の割合である
- $\mathrm{TPR}(a)$、$\mathrm{FPR}(a)$：群 $a$ の真陽性率と偽陽性率
- $\Delta \mathrm{TPR}$：$\max_a \mathrm{TPR}(a) - \min_a \mathrm{TPR}(a)$
- $\Delta \mathrm{FPR}$：$\max_a \mathrm{FPR}(a) - \min_a \mathrm{FPR}(a)$

```math
\mathrm{DPD} = \max_a s(a) - \min_a s(a), \qquad
\mathrm{DPR} = \frac{\min_a s(a)}{\max_a s(a)}, \qquad
\mathrm{EOD} = \max\bigl(\Delta \mathrm{TPR},\ \Delta \mathrm{FPR}\bigr)
```

| 名前 | 量 | fairlearn の関数 |
|---|---|---|
| dpd | DPD | demographic_parity_difference |
| dpr | DPR | demographic_parity_ratio |
| eod | EOD | equalized_odds_difference |

29 CFR 1607.4(D) の 5 分の 4 のしきい値は、既定の値にしない。fairlearn は、このしきい値の適用を多くの場面で誤りとする。成果物は、理由を記載して 0.8 を選択してもよい。

### 指摘

| kind | 区分 | location | value | message |
|---|---|---|---|---|
| dpd、dpr、eod | なし | 記録のパス | $\hat v_q(\delta)$ | {metric} は {value}（{群の数} 群） |

fairlearn の関数が例外を送信すると、fairness.py が失敗し、判定の値は情報不足になる。message は、[checks.md](checks.md)「情報不足の行」の共通の message である。

## nw-quantization：量子化とアナログの計算の誤差

### 入力と量

評価の記録のキー pairs の各要素は、次の 2 個のキーを有する。

- reference：FP32 で計算した出力 $x$ を追加した npy のパス
- quantized：量子化したモデルで計算した出力 $y$ を追加した npy のパス

検査は、スクリプト jobs/arrays.py を実行し、NumPy で量を計算する（neuralware-models「量子化、低精度の演算、アナログの計算」）。arrays.py は、各組の 2 個の配列を、64 ビットの浮動小数点数にして平らにする。そして、全ての組の配列を順につないで、$x$ と $y$ にする。つなぐことは、仮説である。

```math
\mathrm{SQNR}(x, y) = 20 \log_{10} \frac{\lVert x \rVert_2}{\lVert x - y \rVert_2}, \qquad
e_{\mathrm{L2}}(x, y) = \sqrt{\frac{\sum_i (x_i - y_i)^2}{\sum_i x_i^2}}
```

2 個の式は、PyTorch の torch.ao.ns.fx.utils の関数 compute_sqnr と compute_normalized_l2_error の式に等しい。検査は PyTorch を使用しない。$\lVert x - y \rVert_2 = 0$ のとき、SQNR は無限大になる。JSON は無限大を書けないので、arrays.py は sqnr の値に null を返す。検査は、null を無限大に読み替え、value を文字列 inf にする。thresholds.py は inf を数の無限大に変換するので、compare が >= の規則では、どのしきい値も満たす。

metric が sqnr か l2 のとき、pairs は必要なキーである。

アナログのインメモリー計算のモデルでは、metric を analog にする。評価の記録のキー analog は、次のキーを有する。

- classes：クラスの数 $K$
- fp：FP32 で計算した予測の記録のパス
- drift：書き込みの後に計算した予測の記録のパス
- hours：書き込みから評価までの時間

予測の記録は、キー items を有する JSON である。items の各要素は、正解 label と予測 pred を有する。誤差 $\varepsilon$ は、上位 1 の誤りの率である。$\varepsilon$ は、予測の記録で label と pred が違う要素の数を、要素の数で割った値である。当て推量の誤差を $\varepsilon^{\mathrm{chance}} = 1 - 1/K$ とする（仮説）。量 $A$ は、Rasch ら 2023 の式 1 である。検査は、hours を message に記載する。

```math
A = 1 - \frac{\varepsilon^{\mathrm{drift}} - \varepsilon^{\mathrm{FP}}}{\varepsilon^{\mathrm{chance}} - \varepsilon^{\mathrm{FP}}}
```

| 名前 | 量 | 計算する場所 |
|---|---|---|
| sqnr | SQNR（dB） | arrays.py の NumPy |
| l2 | 正規化 L2 誤差 $e_{\mathrm{L2}}$ | arrays.py の NumPy |
| analog | $A$ | ハーネスの Python |

### 指摘

| kind | 区分 | location | value | message |
|---|---|---|---|---|
| sqnr、l2 | なし | 記録のパス | $\hat v_q(\delta)$ | {metric} は {value} |
| analog | なし | 記録のパス | $\hat v_q(\delta)$ | analog は {value}（{hours} 時間） |

情報不足になる場合は、[checks.md](checks.md)「評価の記録」の場合と、次の場合である。

| 場合 | message |
|---|---|
| metric が sqnr か l2 で、pairs がないか、pairs が空の列である | 記録にキー pairs がない。（空の列のときも同じ。） |
| 組の 2 個の配列の形が違う | {reference のパス}、{quantized のパス} の配列の形が違う：{2 個の形} |
| metric が analog で、analog に hours がない | 書き込みから評価までの時間がない。 |

## nw-ratio：参照モデルに対する比

### 入力と量

MLPerf Inference の規則は、品質の目標を、FP32 か FP16 の参照モデルの値 $Q_{\mathrm{ref}}$ に対する比で規定する（neuralware-models「分類の性能と品質の目標」）。規則のパラメーター of は、値が高いほど品質が良い量の規則 $q'$ を指す。$q'$ のパラメーターの compare は >= である。評価の記録のキーは、参照の値 $Q_{\mathrm{ref}}$ を表す reference である。

```math
\hat v_q(\delta) = \frac{\hat v_{q'}(\delta)}{Q_{\mathrm{ref}}}
```

$\hat v_{q'}(\delta)$ は、$q'$ の検査が、欄 results.$q'$.records の記録から計算する。この欄は、成果物の YAML のヘッダーにある。欄に記載する記録のパスは、成果物のディレクトリーからの相対パスである。

しきい値 $\alpha_q = \theta_q(\delta)$ は、成果物が記載する（決定 42）。compare は >= である。MLPerf の規則の値（0.95、0.97、0.99、0.999）は、成果物が選べる値の例である。

| 名前 | 量 |
|---|---|
| ratio | $\hat v_{q'}(\delta) / Q_{\mathrm{ref}}$ |

### 指摘

| kind | 区分 | location | value | message |
|---|---|---|---|---|
| ratio | なし | 記録のパス | $\hat v_q(\delta)$ | 参照に対する比は {value} |

情報不足になる場合は、[checks.md](checks.md)「評価の記録」の場合と、次の場合である。$Q_{\mathrm{ref}} = 0$ の場合は、「評価の記録」の分母が 0 の場合に該当する。

| 場合 | message |
|---|---|
| 規則の表に、ID が of の規則がない | 規則 {of} がない。 |
| $q'$ の compare が >= でない | 規則 {of} の量は、値が低いほど良い。 |
| 欄 results.$q'$.records に記録がない | 規則 {of} の記録がない。 |
| $q'$ の検査が情報不足になる | $q'$ の検査の message |

## nw-robustness：破損への頑健性

### 入力と量

評価の記録は、次のキーを有する。

- corruptions：破損の名前 $c$ ごとに、強さ $h$ の文字列 "1"〜"5" から、予測の記録のパスへの対応
- clean：破損のない入力に対する予測の記録のパス
- baseline：キー corruptions と clean を有する。corruptions は、破損の名前 $c$ ごとに、AlexNet の誤差 $E^{\mathrm{AlexNet}}_{h,c}$ を強さの順に 5 個列挙した列である。clean は、破損のない入力に対する AlexNet の誤差 $E^{\mathrm{AlexNet}}_{\mathrm{clean}}$ である

予測の記録の形は、nw-quantization の予測の記録と同じである。ImageNet-C の破損は 15 種である。baseline の値は、Hendrycks と Dietterich 2019 が公開した値を写す（仮説）。$E^{f}_{h,c}$ は、予測の記録から計算した上位 1 の誤差である（neuralware-models「頑健性」）。$\mathcal{C}$ は、記録の corruptions にある破損の集合である。

```math
\mathrm{CE}^{f}_{c} = \frac{\sum_{h=1}^{5} E^{f}_{h,c}}{\sum_{h=1}^{5} E^{\mathrm{AlexNet}}_{h,c}}, \qquad
\mathrm{Relative\ CE}^{f}_{c} = \frac{\sum_{h=1}^{5} \bigl(E^{f}_{h,c} - E^{f}_{\mathrm{clean}}\bigr)}{\sum_{h=1}^{5} \bigl(E^{\mathrm{AlexNet}}_{h,c} - E^{\mathrm{AlexNet}}_{\mathrm{clean}}\bigr)}
```

| 名前 | 量 |
|---|---|
| mce | $\frac{1}{\lvert\mathcal{C}\rvert} \sum_{c \in \mathcal{C}} \mathrm{CE}^{f}_{c}$ |
| relative-mce | $\frac{1}{\lvert\mathcal{C}\rvert} \sum_{c \in \mathcal{C}} \mathrm{Relative\ CE}^{f}_{c}$ |

### 指摘

| kind | 区分 | location | value | message |
|---|---|---|---|---|
| mce、relative-mce | なし | 記録のパス | $\hat v_q(\delta)$ | {metric} は {value} |

情報不足になる場合は、[checks.md](checks.md)「評価の記録」の場合と、次の場合である。分母が 0 の場合の分母の名前は、「{c} の AlexNet の誤差」か「{c} の AlexNet の誤差の差」である。

| 場合 | message |
|---|---|
| 破損 $c$ の強さの記録が 5 個でない | 破損 {c} の強さの記録が 5 段階でない。 |

## nw-neurobench：NeuroBench の量

### 入力と量

評価の記録は、次のキーを有する。

- model：ONNX のモデルのパス
- layers：層の列。各要素は、weight と inputs を有する。weight は、層の重みを有する ONNX の初期値（initializer）の名前である。inputs は、その層の入力の活性を記録した npy のパスである

検査は、スクリプト jobs/arrays.py を実行し、NeuroBench（Yik ら 2025）の量を NumPy で計算する（neuralware-models「スパイクの数とエネルギーの指標」）。検査は、neurobench と snnTorch を使用せず、モデルを実行しない。arrays.py は、onnx でモデルの初期値を参照し、npy の入力の活性と合わせて量を計算する。

式の記号は、次のとおりである。

- $\mathcal{W}$：モデルの全ての初期値の集合
- $\mathrm{bytes}(w)$：初期値 $w$ の配列のバイト数
- $W_l$：層 $l$ の重み。形は（出力の数 $n^{\mathrm{out}}_l$）×（入力の数 $n^{\mathrm{in}}_l$）である
- $X_l$：層 $l$ の入力の活性。npy の配列を、形が（時刻の数 $T_l$）×（$n^{\mathrm{in}}_l$）の行列にしたものである
- $\#[\cdot]$：条件を満たす要素の数、$\lvert A \rvert$：配列 $A$ の要素の数
- $\mathbb{1}[\cdot]$：要素ごとに、条件を満たせば 1、満たさなければ 0 にした行列

```math
M_{\mathrm{fp}} = \sum_{w \in \mathcal{W}} \mathrm{bytes}(w), \qquad
S_{\mathrm{conn}} = \frac{\sum_l \#[W_l = 0]}{\sum_l \lvert W_l \rvert}, \qquad
S_{\mathrm{act}} = \frac{\sum_l \#[X_l = 0]}{\sum_l \lvert X_l \rvert}
```

```math
E_l = \mathbf{1}^{\top} \bigl( \mathbb{1}[W_l \ne 0] \, \mathbb{1}[X_l \ne 0]^{\top} \bigr) \mathbf{1}, \qquad
\mathrm{SynOps}_{\mathrm{dense}} = \sum_l n^{\mathrm{out}}_l \, n^{\mathrm{in}}_l \, T_l
```

$E_l$ は、層 $l$ の実効の演算の数である。$E_l$ は、重みが 0 でなく、かつ入力の活性も 0 でない組（出力、入力、時刻）の数である。入力の活性の全ての要素が 0 か 1 の層は、スパイクの層である。スパイクの層では積を計算しないので、$E_l$ を AC として計数する。ほかの層では、$E_l$ を MAC として計数する。$L_{\mathrm{spike}}$ は、スパイクの層の集合である。

```math
\mathrm{SynOps}_{\mathrm{AC}} = \sum_{l \in L_{\mathrm{spike}}} E_l, \qquad
\mathrm{SynOps}_{\mathrm{MAC}} = \sum_{l \notin L_{\mathrm{spike}}} E_l
```

| 名前 | 量 |
|---|---|
| footprint | モデルを表すメモリーの量（フットプリント）$M_{\mathrm{fp}}$。単位はバイト |
| connection-sparsity | $S_{\mathrm{conn}}$ |
| activation-sparsity | $S_{\mathrm{act}}$ |
| synops-dense | $\mathrm{SynOps}_{\mathrm{dense}}$ |
| synops-mac | $\mathrm{SynOps}_{\mathrm{MAC}}$ |
| synops-ac | $\mathrm{SynOps}_{\mathrm{AC}}$ |

$M_{\mathrm{fp}}$ は、layers に挙げない初期値も含む。$S_{\mathrm{conn}}$ は、layers の重みだけから計算する。nw-neurobench の 6 個の量は、ニューロンの状態の更新を含まない。エネルギーは、nw-energy で扱う。

### 指摘

| kind | 区分 | location | value | message |
|---|---|---|---|---|
| 量の名前 | なし | 記録のパス | $\hat v_q(\delta)$ | {metric} は {value} |

情報不足になる場合は、[checks.md](checks.md)「評価の記録」の場合と、次の場合である。

| 場合 | message |
|---|---|
| 次のどれか<br>・モデルか npy を読めない<br>・weight の名前の初期値がない<br>・npy の要素の数を $n^{\mathrm{in}}_l$ で割り切れない | [checks.md](checks.md)「情報不足の行」の共通の message（arrays.py が失敗した） |
| 量の分母が 0 で、arrays.py が量に null を返した | {metric} を計算できない。 |

## nw-energy：推論ごとのエネルギー

### 入力と量

NeuroBench のシステムのトラックは、実機で電力を測定する（neuralware-models「スパイクの数とエネルギーの指標」）。評価の記録は、次のキーを有する。

- device：機器の名前
- inferences：推論の数 $n$
- samples：時刻 $t_k$（s）と電力 $P_k$（W）の組 $[t_k, P_k]$ の列（仮説）

検査は、推論ごとのエネルギーを、台形の公式で計算する（仮説）。

```math
\hat v_q(\delta) = \frac{1}{n} \sum_{k} \frac{(P_k + P_{k+1})(t_{k+1} - t_k)}{2}
```

| 名前 | 量 |
|---|---|
| energy | 推論ごとのエネルギー（J） |

### 指摘

| kind | 区分 | location | value | message |
|---|---|---|---|---|
| energy | なし | 記録のパス | $\hat v_q(\delta)$ | 推論ごとのエネルギーは {value} J（{device}） |

情報不足になる場合は、[checks.md](checks.md)「評価の記録」の場合と、次の場合である。$n = 0$ の場合は、「評価の記録」の分母が 0 の場合に該当する。

| 場合 | message |
|---|---|
| samples の時刻が、狭義の増加の順に並ばない | 時刻が順に並ばない。 |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-25 | 最初の版 |
| 2026-11-25 | 実装に合わせて修正した。nw-quantization と nw-neurobench の式を、arrays.py の NumPy の計算にした。実装が参照しないキーを除いた。情報不足の行を message の表にした |
