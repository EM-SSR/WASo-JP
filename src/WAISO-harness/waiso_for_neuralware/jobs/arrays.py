"""配列から量を計算する。量子化の誤差（SQNR、正規化 L2 誤差）と、NeuroBench の量（neuralware/metrics.md）。

waiso_for_neuralware/runner.py が、NumPy と onnx を入れた uv の環境で走らせる。waiso のパッケージを読み込まない。
入力は標準入力の JSON {"task": ..., ...}、出力は標準出力の JSON。
NeuroBench の量は、ONNX のモデルの重みと、層ごとに記録した入力の活性（npy、形は時刻 × 入力）から計算する。
"""
import json
import sys

import numpy as np


def quantization(pairs):
    """全ての組の配列を平らにしてつなぐ。SQNR = 20 log10(‖x‖ / ‖x − y‖)、e_L2 = sqrt(Σ(x − y)² / Σx²)。"""
    xs, ys = [], []
    for ref, quant in pairs:
        x, y = np.load(ref), np.load(quant)
        if x.shape != y.shape:
            return {"error": "shape", "location": f"{ref}、{quant}", "shapes": [list(x.shape), list(y.shape)]}
        xs.append(x.ravel().astype(np.float64))
        ys.append(y.ravel().astype(np.float64))
    x, y = np.concatenate(xs), np.concatenate(ys)
    noise = np.linalg.norm(x - y)
    # 誤差が 0 のとき SQNR は無限大で、JSON に書けないので null にする
    sqnr = None
    if noise > 0:
        sqnr = float(20 * np.log10(np.linalg.norm(x) / noise))
    return {"sqnr": sqnr, "l2": float(np.sqrt(np.sum((x - y) ** 2) / np.sum(x ** 2)))}


def neurobench(model, layers):
    """M_fp（重みのバイト数）、S_conn（0 の重みの割合）、S_act（0 の活性の割合）、SynOps。

    layers の各要素は {"weight": ONNX の初期値の名前, "inputs": npy のパス}。重みの形は（出力 × 入力）である。
    """
    import onnx
    from onnx import numpy_helper

    weights = {t.name: numpy_helper.to_array(t) for t in onnx.load(model).graph.initializer}
    footprint = sum(int(w.nbytes) for w in weights.values())
    used = [weights[layer["weight"]] for layer in layers]
    zeros = sum(int(np.sum(w == 0)) for w in used)
    total = sum(int(w.size) for w in used)
    out = {"footprint": footprint, "connection-sparsity": zeros / total if total else None}
    act_zero = act_total = 0
    mac = ac = dense = 0
    for layer, w in zip(layers, used):
        x = np.load(layer["inputs"]).reshape(-1, w.shape[1])
        act_zero += int(np.sum(x == 0))
        act_total += int(x.size)
        effective = int(np.sum((w != 0).astype(np.int64) @ (x != 0).astype(np.int64).T))
        dense += int(w.shape[0] * w.shape[1] * x.shape[0])
        # 入力が 0 か 1 のスパイクの層は、積を計算しないので加算（AC）として数える
        if np.isin(x, (0, 1)).all():
            ac += effective
        else:
            mac += effective
    out.update({"activation-sparsity": act_zero / act_total if act_total else None,
                "synops-dense": dense, "synops-mac": mac, "synops-ac": ac})
    return out


def main():
    data = json.load(sys.stdin)
    if data["task"] == "quantization":
        out = quantization(data["pairs"])
    else:
        out = neurobench(data["model"], data["layers"])
    json.dump(out, sys.stdout)


if __name__ == "__main__":
    main()
