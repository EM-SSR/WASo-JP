"""成形部品の良否を、測った 4 個の値から判定するモデル（PCHK）。

部品の特徴量の名前、呼び寸法、公差、標準化の尺度は、要求仕様（PCHK-SYRS）とデータの記録（PCHK-DATR）の値である。
"""

VERSION = "1.0.0"

# 特徴量の順。ONNX のモデルの入力の列も、この順である
FEATURES = ("diameter", "thickness", "warp", "mass")

# 呼びの値（mm、mm、mm、g）。反りの呼びの値は 0 である
NOMINAL = {"diameter": 20.0, "thickness": 3.0, "warp": 0.0, "mass": 1.2}

# 標準化の尺度。製造のばらつきの標準偏差（ライン A）と同じ値にした
SCALE = {"diameter": 0.05, "thickness": 0.03, "warp": 0.06, "mass": 0.03}
