# 言語以外のモデルと従来型以外のニューラルネットワーク：出典の記録

[neuralware-models.md](../neuralware-models.md) に書いた数値と主張の出典である。規格の版、価格、状態は、全て 2026-11-24 に発行元の公式ページで確認した。ISO の価格は英語版の PDF の価格で、単位はスイスフラン（CHF）である。JSA の価格は、英語版の税込みの価格である。

## ISO と ISO/IEC の規格のページ

「ISO 番号」は `https://www.iso.org/standard/{番号}.html` のページである。番号は、[SC 42 の規格の一覧](https://www.iso.org/committee/6794475/x/catalogue/p/1/u/0/w/0/d/0)から取った。位置は、全て Abstract の欄、General information の欄、Life cycle の欄のどれかである。

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| ISO/IEC TS 4213 の版、価格、状態 | ISO 79799 | General information | 2022-10、33 ページ、90.92、CHF 159 |
| DIS 4213 の範囲と状態 | ISO 89455 | Abstract、Life cycle | 61 ページ、40.60、CHF 67。「classification, regression, clustering and recommendation tasks」 |
| ISO/IEC TS 25058 の版、価格、状態 | ISO 82570 | General information | 2024-01、20 ページ、90.92、CHF 135 |
| 25058 の第 2 版 | ISO 91881 | General information | AWI 25058、20.00、Edition 2 |
| ISO/IEC TR 24372 | ISO 78508 | General information | 2021-12、32 ページ、60.60、CHF 159 |
| ISO/IEC TR 17903 | ISO 85078 | General information | 2024-05、25 ページ、60.60、CHF 135 |
| ISO/IEC TR 20226 と範囲 | ISO 86177 | Abstract、General information | 2025-07、61 ページ、60.60、CHF 204。「and related potential metrics」 |
| ISO/IEC 24029-3 | ISO 86901 | General information | FDIS、50.00。「Methodology for the use of statistical methods」 |
| ISO 21448 と次の版 | ISO 77490 | General information、Life cycle | 2022-06、181 ページ、90.92、CHF 227。ISO/WD 21448 に置き換わる |
| ISO/PAS 8800 | ISO 83303 | General information | 2024-12、172 ページ、ISO/TC 22/SC 32、60.60、CHF 227 |

## OBP で読んだ箇条

OBP は `https://www.iso.org/obp/ui/en/#iso:std:{規格}:ed-1:v1:en` の形のページである。式は画像で表示されるので、画面を拡大して読んだ。

| 主張 | 出典 | 位置 | 出典の値か一文 |
|---|---|---|---|
| 正解率の式 | ISO/IEC TS 4213 | 3.2.6 | $a = (T_P + T_N)/(T_P + F_P + T_N + F_N)$ |
| F1 の式 | 同上 | 3.2.8 | $F_1 = 2T_P/(2T_P + F_P + F_N)$ |
| 適合率、再現率、特異度の式 | 同上 | 3.2.9〜3.2.11 | $p = T_P/(T_P+F_P)$、$r = T_P/(T_P+F_N)$、$s = T_N/(T_N+F_P)$ |
| 偽陽性率の式 | 同上 | 3.2.12 | $F_{P,R} = F_P/(F_P + T_N)$ |
| 箇条 6 と 7 の項目 | 同上 | 目次 | 6.3〜6.6 は 2 値、多クラス、多ラベル、計算量。7.2〜7.7 は 6 個の検定 |
| 25058 はしきい値を示さない | ISO/IEC TS 25058 | 序文 | 「This document does not state exact measurements and thresholds」 |
| 24372 の箇条 | ISO/IEC TR 24372 | 目次 | 8.4 Machine learning、8.5 Metaheuristics |
| 17903 の箇条 | ISO/IEC TR 17903 | 目次 | 6.1 Datatypes、7.2 Measures |
| 8800 は 26262 と 21448 を変え、広げる | ISO/PAS 8800 | 序文 | 「tailors or extends existing approaches currently defined in the ISO 26262 series and in ISO 21448」 |
| 受容基準の定義と例 | ISO 21448 | 3.1 | 「a reasonable level of risk of one accident per X km is derived」 |
| 妥当性確認の目標の定義と例 | ISO 21448 | 3.33 | 「No hazardous behaviour of the functionality during a Y hour endurance run」 |

## JSA

JSA Webdesk（`https://webdesk.jsa.or.jp/`）のキーワード検索で、規格番号を検索した。

| 主張 | 検索の語 | 出典の値 |
|---|---|---|
| ISO 21448 の価格と対訳版 | 21448 | 英語 49,940 円。対訳 380 ページ、85,327 円。JIS 0 件 |
| ISO/PAS 8800 の価格と対訳版 | 8800 | 英語 49,940 円。対訳 360 ページ、85,327 円。JIS 2 件は JIS C 8800 と JIS K 8800 |
| ISO/IEC TS 4213 の価格 | 4213 | 34,980 円、邦訳なし。JIS 3 件は JIS B 4213 と JIS C 4213 |
| ほかの規格の価格 | 25058、24372、17903、20226、24029 | 29,700 円、34,980 円、29,700 円、44,880 円。24029-1 は 34,980 円、-2 は 29,700 円。JIS は全て 0 件 |

## ISO 以外の発行元の資料

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| IEEE 3129 の状態と範囲 | [IEEE 3129](https://standards.ieee.org/ieee/3129/10747/) | ページの上部 | Active Standard、承認 2023-02-15、発行 2023-06-02。「a set of indicators for common corruption and adversarial attacks」 |
| IEEE P3109 の状態 | [IEEE P3109](https://standards.ieee.org/ieee/3109/11165/) | ページの上部 | Active PAR、PAR の承認 2023-02-15 |
| P3109 の範囲 | [作業部会の公開ページ](https://sagroups.ieee.org/p3109wgpublic/) | Scope | 「defines a binary arithmetic and data format for machine learning-optimized domains」 |
| NNEF の版 | [Khronos NNEF Registry](https://registry.khronos.org/NNEF/) | 本文 | 1.0.5（2022-02-16）。2.0 を作成中 |
| ONNX の IR の版と opset | [Versioning.md（v1.23.2）](https://github.com/onnx/onnx/blob/v1.23.2/docs/Versioning.md) | 版の表 | 1.23.0 は IR 14、opset 28 |
| QuantizeLinear の式と型 | [ONNX のページ](https://onnx.ai/onnx/operators/onnx__QuantizeLinear.html) | 本文 | 「y = saturate((x / y_scale) + y_zero_point)」。偶数への丸め。int8 は [-128, 127] |
| check_model の検査 | [checker.py（v1.23.2）](https://github.com/onnx/onnx/blob/v1.23.2/onnx/checker.py) | check_model の docstring | 「If True, the function also runs shape inference check.」 |
| infer_shapes の strict_mode | [shape_inference.py（v1.23.2）](https://github.com/onnx/onnx/blob/v1.23.2/onnx/shape_inference.py) | infer_shapes の docstring | 「Stricter shape inference, it will throw errors if any」 |
| NNEF の validate.py | [nnef-pyproject の README](https://github.com/KhronosGroup/NNEF-Tools/blob/main/nnef-pyproject/README.md) | 本文 | 「it prints the first error and stops parsing」 |
| NIR の保存の形と型の検査 | [NIR の README と graph.py](https://github.com/neuromorphs/NIR) | README の Usage、validate_structure、check_types | nir.write と nir.read。h5py で読む。辺の端の存在、辺の重複、型の一致を検査する |
| MLPerf の品質の目標 | [inference_rules.adoc](https://github.com/mlcommons/inference_policies/blob/master/inference_rules.adoc) | Edge の表 | ResNet50-v1.5 は「99% of FP32 (76.46%)」。YOLO11l は 95 % と 99 % |
| PointPainting の目標 | 同上 | Edge の表 | 「99.9% of FP32 (0.5425 mAP)」 |
| Closed の部門の定義 | 同上 | Closed Division | 「The closed division allows calibration for quantization and does not allow any retraining.」 |
| 比の値 0.97 と、FP16 の参照 | 同上 | Datacenter の表 | E2E-RAG は「97% of FP32」。Llama3.1-405B は「99% of FP16」 |
| MLPerf の量子化の規則 | 同上 | Weight Definition and Quantization | 「The quantization method must be publicly described at a level where it could be reproduced.」 |
| 規則の版 | 同上 | 最後のコミット | 2026-08-20 |

## 論文

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| フットプリントの式 | [Yik ら 2025（arXiv 第 5 版）](https://arxiv.org/abs/2304.04640) | Methods、Footprint | パラメーター $p_i$ とバッファー $q_j$ のバイト数の和 |
| 結合のスパース率と活性のスパース率 | 同上 | Methods | 0 の重みの数を重みの総数で割る。0 の活性の数をニューロンの数で割る |
| 実効の演算の計数の方法 | 同上 | Methods、Synaptic operations | 0 でない重みと活性を 1 にして順方向に計算し、出力を追加する |
| AC と MAC の区別 | 同上 | 同上 | 活性が [-1, 0, 1] の値だけのときが AC |
| ニューロンの更新は計数しない | 同上 | Algorithm Track Limitations | 「currently does not account for neuron updates」 |
| アナログと連続時間は未定義 | 同上 | 同上 | 「the metric measurements are not yet defined for those execution settings」 |
| システムのトラックは正しさのしきい値を課さない | 同上 | System Track、Correctness | 「No correctness thresholds are imposed on submissions」 |
| NIR の要素の数 | [Pedersen ら 2024](https://arxiv.org/abs/2311.14641) | Computational primitives | 11 個の基本の要素と 3 個の高次の要素 |
| NIR はプラットフォームの差を修正しない | 同上 | NIR axioms | 「NIR's objective is not to rectify discrepancies arising from mismatches between platforms」 |
| 畳み込みの SNN の正解率 | 同上 | Table 1 の本文 | 平均 97.7 %、標準偏差 0.9 % |
| P3109 の形式のパラメーター | [Fitzgibbon ら 2026](https://arxiv.org/abs/2606.04028) | III 節 | $K \ge 3$、符号付きは $1 \le P < K$。バイアスは $2^{K-P-1}$、符号なしは $2^{K-P}$ |
| AIMC の正規化した精度 | [Rasch ら 2023](https://arxiv.org/abs/2302.08469) | 式 (1) | $A^{1h}$ は FP32 と偶然の誤差で正規化する |
| 同等の精度の目標 | 同上 | 2.2 節 | 「We define our iso-accuracy target as A1h > 99%」 |
| 11 個のうち 5 個が目標に達した | 同上 | Table 3 の本文 | 「five out of the 11 AI workloads can be trained to reach the A1h > 99%」 |
| CE と Relative CE の式 | [Hendrycks と Dietterich 2019](https://arxiv.org/abs/1903.12261) | 第 3 節 | 5 段階の誤差の和を AlexNet の和で割る |
| 15 種の破損と 5 段階 | 同上 | 第 3 節 | 「Each type of corruption has five levels of severity, resulting in 75 distinct corruptions.」 |
| SQNR と正規化 L2 誤差 | [torch/ao/ns/fx/utils.py](https://github.com/pytorch/pytorch/blob/main/torch/ao/ns/fx/utils.py) | compute_sqnr、compute_normalized_l2_error | `20 * torch.log10(Ps / Pn)` |

## ツール

ライセンスと最新版は、GitHub の API（repos と releases/latest）で読んだ。NNEF-Tools のライセンスは、API が値を返さなかった。そこで、README のバッジ（Apache 2.0）と、nnef-pyproject の pyproject.toml の分類（Apache Software License、1.0.10）で確認した。PyTorch は、API が NOASSERTION を返した。LICENSE のファイルは BSD 形式の条文である。

| ツール | リポジトリー | ライセンス | 最新版と日付 |
|---|---|---|---|
| neurobench | NeuroBench/neurobench | Apache-2.0 | 2.4.0（2026-11-10） |
| NIR | neuromorphs/NIR | BSD-3-Clause | v1.0.8（2026-07-06） |
| onnx | onnx/onnx | Apache-2.0 | v1.23.2（2026-10-06） |
| NNEF-Tools | KhronosGroup/NNEF-Tools | Apache 2.0 | パーサー 1.0.10 |
| PyTorch | pytorch/pytorch | BSD 形式 | v2.15.0（2026-10-28） |
| snnTorch | jeshraghian/snntorch | MIT | v0.8.1（2024-03-17） |
| mlcommons/inference | mlcommons/inference | Apache-2.0 | v5.1.1（2025-10-28） |
| hendrycks/robustness | hendrycks/robustness | Apache-2.0 | リリースなし |

## 経緯

1. 2026-11-24 に、method.md、requirements.md、formalization/tree.md、profiles/generalization.md、決定 36、37、42、47 と、neuralware-standards.md を読んだ。調査する点を 4 個に分割した。
2. ISO のページは、内蔵のブラウザーで iso.org を開き、同じオリジンから取得した。
3. 決定 36 で、OBP を開いた。ISO/IEC TS 4213 の式は画像であったので、画面を拡大して読んだ。
4. JSA Webdesk のキーワード検索は、ページの JavaScript の関数と同じ要求で結果を取得した。規格番号に一致する JIS は、別の分野の規格だけであった。
5. IEEE のページを curl で読む試みは、User-Agent を変えたため権限で停止した。method.md に従い User-Agent は既定のままにし、WebFetch で読んだ。IEEE 3129 の価格は、ページに表示がなかった。
6. GitHub の API は、途中で回数の制限に達した。onnxruntime と aihwkit のライセンスは確認できなかったので、ツールの表から外した。
7. 論文は、全て arXiv の PDF の本文を pdftotext で読んだ。ダウンロードしたファイルは、スクラッチパッドの新しいディレクトリーに置いた。
