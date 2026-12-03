"""訓練データでモデルを学習し、重みを JSON に書く（PCHK-SDD の「学習」）。

python -m partcheck.train 訓練データの CSV 重みの JSON
"""
import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

from partcheck import FEATURES, NOMINAL, SCALE, data, mlp


@dataclass(frozen=True)
class Settings:
    """学習の設定。値を選んだ理由は、ソフトウェア設計ドキュメント（PCHK-SDD）にある。"""
    hidden: int = 12
    epochs: int = 60
    batch: int = 32
    lr: float = 0.01
    seed: int = 3


SETTINGS = Settings()


def fit(parts: list[data.Part]) -> mlp.Mlp:
    xs = [data.standardize(p.values) for p in parts]
    ys = [p.label for p in parts]
    model = mlp.init(SETTINGS.hidden, SETTINGS.seed)
    return mlp.train(model, xs, ys, SETTINGS.epochs, SETTINGS.batch, SETTINGS.lr, SETTINGS.seed)


def main(argv: list[str]) -> int:
    parts = data.read_csv(Path(argv[0]))
    model = fit(parts)
    xs = [data.standardize(p.values) for p in parts]
    # 標準化の値は、ONNX のモデルの最初の Sub と Div の値になる
    doc = {"features": list(FEATURES), "mean": [NOMINAL[n] for n in FEATURES], "scale": [SCALE[n] for n in FEATURES],
           "settings": asdict(SETTINGS), "train_loss": mlp.loss(model, xs, [p.label for p in parts]), "model": mlp.to_dict(model)}
    Path(argv[1]).write_text(json.dumps(doc, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
