"""Neuralware の検査が jobs/ のスクリプトを走らせる。版は neuralware/checks.md「ツール」の版である。

量子化の誤差と NeuroBench の量は、metrics.md の式を NumPy で計算する。PyTorch と neurobench は入れない。
SQNR の式は torch.ao.ns.fx.utils の compute_sqnr の式に、正規化 L2 誤差の式は compute_normalized_l2_error の式に等しい。
"""
from pathlib import Path

from waiso_auth import jobs

JOBS = Path(__file__).resolve().parent / "jobs"
PINS = {"formats": ["onnx==1.23.2", "nir==1.0.8", "nnef==1.0.10"], "fairness": ["fairlearn==0.15.0"],
        "arrays": ["numpy==2.5.5", "onnx==1.23.2"]}


def run(job, *args, stdin=None):
    return jobs.run(JOBS / f"{job}.py", PINS[job], *args, stdin=stdin)
