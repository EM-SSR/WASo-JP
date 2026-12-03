"""隠れ層が 1 層の多層パーセプトロン（PCHK-SDD の「モデル」）。標準ライブラリーだけで、学習と推論を計算する。

入力は標準化した 4 個の特徴量 x、出力は不良の確率 p である。隠れ層の活性化関数は ReLU である。

    h = max(0, W1 x + b1)、z = W2 h + b2、p = 1 / (1 + exp(−z))

W1 の形は（隠れ層の幅）×（入力の数）、W2 の形は 1 ×（隠れ層の幅）である。ONNX の Gemm の transB = 1 の重みと同じ形である。
"""
import math
import random
from dataclasses import dataclass, field

INPUTS = 4


@dataclass
class Mlp:
    w1: list[list[float]]
    b1: list[float]
    w2: list[float]
    b2: float

    @property
    def hidden(self) -> int:
        return len(self.b1)


@dataclass
class Adam:
    """Kingma と Ba 2015 の Adam。モーメントは、パラメーターの平らな列の順に持つ。"""
    lr: float
    beta1: float = 0.9
    beta2: float = 0.999
    eps: float = 1e-8
    step: int = 0
    m: list[float] = field(default_factory=list)
    v: list[float] = field(default_factory=list)

    def update(self, theta: list[float], grad: list[float]) -> list[float]:
        if not self.m:
            self.m, self.v = [0.0] * len(theta), [0.0] * len(theta)
        self.step += 1
        c1, c2 = 1 - self.beta1 ** self.step, 1 - self.beta2 ** self.step
        out = []
        for k, (t, g) in enumerate(zip(theta, grad)):
            self.m[k] = self.beta1 * self.m[k] + (1 - self.beta1) * g
            self.v[k] = self.beta2 * self.v[k] + (1 - self.beta2) * g * g
            out.append(t - self.lr * (self.m[k] / c1) / (math.sqrt(self.v[k] / c2) + self.eps))
        return out


def init(hidden: int, seed: int) -> Mlp:
    """He の初期値（重みの標準偏差 √(2 / 入力の数)）。"""
    rng = random.Random(seed)
    w1 = [[rng.gauss(0.0, math.sqrt(2 / INPUTS)) for _ in range(INPUTS)] for _ in range(hidden)]
    w2 = [rng.gauss(0.0, math.sqrt(2 / hidden)) for _ in range(hidden)]
    return Mlp(w1, [0.0] * hidden, w2, 0.0)


def sigmoid(z: float) -> float:
    if z >= 0:
        return 1 / (1 + math.exp(-z))
    e = math.exp(z)
    return e / (1 + e)


def hidden_layer(model: Mlp, x: list[float]) -> list[float]:
    return [max(0.0, sum(w * xi for w, xi in zip(row, x)) + b) for row, b in zip(model.w1, model.b1)]


def logit(model: Mlp, h: list[float]) -> float:
    return sum(w * hi for w, hi in zip(model.w2, h)) + model.b2


def predict(model: Mlp, x: list[float]) -> float:
    return sigmoid(logit(model, hidden_layer(model, x)))


def flatten(model: Mlp) -> list[float]:
    return [w for row in model.w1 for w in row] + model.b1 + model.w2 + [model.b2]


def unflatten(theta: list[float], hidden: int) -> Mlp:
    n1 = hidden * INPUTS
    w1 = [theta[j * INPUTS:(j + 1) * INPUTS] for j in range(hidden)]
    return Mlp(w1, theta[n1:n1 + hidden], theta[n1 + hidden:n1 + 2 * hidden], theta[-1])


def gradient(model: Mlp, x: list[float], y: int) -> list[float]:
    """1 個の標本の、ロジットの 2 値交差エントロピーの勾配。∂L/∂z = p − y。"""
    h = hidden_layer(model, x)
    dz = sigmoid(logit(model, h)) - y
    # ReLU の微分は、h > 0 で 1、ほかで 0 である
    dh = [dz * w * float(hi > 0) for w, hi in zip(model.w2, h)]
    dw1 = [d * xi for d in dh for xi in x]
    return dw1 + dh + [dz * hi for hi in h] + [dz]


def loss(model: Mlp, xs: list[list[float]], ys: list[int]) -> float:
    """平均の 2 値交差エントロピー。log(0) を避けるため、確率を [1e-12, 1 − 1e-12] に収める。"""
    total = 0.0
    for x, y in zip(xs, ys):
        p = min(max(predict(model, x), 1e-12), 1 - 1e-12)
        total -= y * math.log(p) + (1 - y) * math.log(1 - p)
    return total / len(xs)


def batch_gradient(model: Mlp, batch: list[tuple[list[float], int]]) -> list[float]:
    total = [0.0] * len(flatten(model))
    for x, y in batch:
        total = [a + b for a, b in zip(total, gradient(model, x, y))]
    return [g / len(batch) for g in total]


def train(model: Mlp, xs: list[list[float]], ys: list[int], epochs: int, batch: int, lr: float, seed: int) -> Mlp:
    """ミニバッチの Adam。エポックごとに、標本の順を乱数の種 seed で混ぜる。"""
    rng = random.Random(seed)
    optimizer = Adam(lr)
    samples = list(zip(xs, ys))
    for _ in range(epochs):
        rng.shuffle(samples)
        for start in range(0, len(samples), batch):
            grad = batch_gradient(model, samples[start:start + batch])
            model = unflatten(optimizer.update(flatten(model), grad), model.hidden)
    return model


def to_dict(model: Mlp) -> dict[str, object]:
    return {"w1": model.w1, "b1": model.b1, "w2": model.w2, "b2": model.b2}


def from_dict(doc: dict) -> Mlp:
    return Mlp([list(map(float, r)) for r in doc["w1"]], list(map(float, doc["b1"])), list(map(float, doc["w2"])),
               float(doc["b2"]))
