# waiso_for_neuralware

ニューラルウェアのプロファイル $\Pi_{\text{NW}}$ の Python のパッケージである。waiso_for_software の上に作る（決定 38）。plugin.py の init が、分野の依存の辺 (NW, SW) を waiso_auth に登録する。その後、NW の成果物には SW の規則と検査も当たる。式は docs/waiso-auth/neuralware/ にある。

| パス | 中身 |
|---|---|
| \_\_init\_\_.py | 分野の名前 NW、親の分野 SW、工程の表のパス |
| records.py | 評価の記録（JSON）の読み取りと、共通の 4 個のキー |
| runner.py | jobs/ のスクリプトを uv の環境で走らせる |
| jobs/ | 外部のライブラリーを使うスクリプト。中身は jobs/README.md |
| checks/ | 14 個の検査と、成果物の型の登録。中身は checks/README.md |
| plugin.py | 管理システムへのつなぎ |

## 量の検査としきい値

14 個の検査のうち 10 個は、成果物がしきい値を書く規則 $Q^{\varnothing}$ の検査である（決定 42）。規則のパラメーターに threshold: artifact と metric を書く。検査は、成果物の YAML のヘッダーの results.ID.records の記録から $\hat v_q(\delta)$ を計算して 1 行で返し、しきい値との比べ方は waiso_auth/thresholds.py が判定する。

量子化の誤差と NeuroBench の量は、metrics.md の式を NumPy で計算する。PyTorch と neurobench は入れない。SQNR の式は torch.ao.ns.fx.utils の compute_sqnr の式に、正規化 L2 誤差の式は compute_normalized_l2_error の式に等しい。NeuroBench の量は、ONNX のモデルの初期値の重みと、層ごとに記録した入力の活性（npy、形は時刻 × 入力）から計算する。
