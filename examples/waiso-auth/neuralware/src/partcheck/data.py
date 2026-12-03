"""合成データを作り、CSV に読み書きする（PCHK-DATR）。

部品の真の寸法を正規分布から引き、公差の外にある部品を不良（label = 1）にする。特徴量は、真の値に測定の誤差を
足した値である。ライン B の製造のばらつきは、ライン A の 1.3 倍である。乱数の種を決めれば、同じデータができる。

python -m partcheck.data 出力のディレクトリー
"""
import csv
import random
import sys
from dataclasses import dataclass
from pathlib import Path

from partcheck import FEATURES, NOMINAL, SCALE

# 製造のばらつきの倍率。ライン A を 1 にする
SPREAD = {"A": 1.0, "B": 1.3}
# 公差。直径と厚さは呼びの値からの差の絶対値、反りは値そのものの上限である
TOLERANCE = {"diameter": 0.10, "thickness": 0.06, "warp": 0.12}
# 測定の誤差の標準偏差
NOISE = {"diameter": 0.01, "thickness": 0.006, "warp": 0.01, "mass": 0.003}
# 質量のばらつき（材料の密度の違い）の標準偏差（g）
MASS_SPREAD = 0.005
SEEDS = {"train": 1, "test": 2}
SIZES = {"train": 2000, "test": 1000}


@dataclass(frozen=True)
class Part:
    line: str
    values: tuple[float, ...]
    label: int


def true_size(rng: random.Random, line: str) -> dict[str, float]:
    s = SPREAD[line]
    diameter = rng.gauss(NOMINAL["diameter"], SCALE["diameter"] * s)
    thickness = rng.gauss(NOMINAL["thickness"], SCALE["thickness"] * s)
    warp = abs(rng.gauss(0.0, SCALE["warp"] * s))
    # 質量は体積に比例する。体積は直径の 2 乗と厚さに比例する
    volume_ratio = (diameter / NOMINAL["diameter"]) ** 2 * (thickness / NOMINAL["thickness"])
    mass = NOMINAL["mass"] * volume_ratio + rng.gauss(0.0, MASS_SPREAD)
    return {"diameter": diameter, "thickness": thickness, "warp": warp, "mass": mass}


def is_defective(size: dict[str, float]) -> int:
    out_of_tolerance = (
        abs(size["diameter"] - NOMINAL["diameter"]) > TOLERANCE["diameter"]
        or abs(size["thickness"] - NOMINAL["thickness"]) > TOLERANCE["thickness"]
        or size["warp"] > TOLERANCE["warp"]
    )
    return int(out_of_tolerance)


def measure(rng: random.Random, size: dict[str, float]) -> tuple[float, ...]:
    return tuple(size[name] + rng.gauss(0.0, NOISE[name]) for name in FEATURES)


def generate(n: int, seed: int) -> list[Part]:
    rng = random.Random(seed)
    parts = []
    for _ in range(n):
        line = rng.choice(("A", "B"))
        size = true_size(rng, line)
        parts.append(Part(line, measure(rng, size), is_defective(size)))
    return parts


def write_csv(path: Path, parts: list[Part]) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(("line", *FEATURES, "label"))
        for p in parts:
            writer.writerow((p.line, *(f"{v:.6f}" for v in p.values), p.label))


def read_csv(path: Path) -> list[Part]:
    with path.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    return [Part(r["line"], tuple(float(r[name]) for name in FEATURES), int(r["label"])) for r in rows]


def standardize(values: tuple[float, ...]) -> list[float]:
    return [(v - NOMINAL[name]) / SCALE[name] for v, name in zip(values, FEATURES)]


def main(argv: list[str]) -> int:
    out = Path(argv[0])
    for split, n in SIZES.items():
        write_csv(out / f"{split}.csv", generate(n, SEEDS[split]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
