"""学習した重みから ONNX のモデルを作り、モデルを動かす（PCHK-SDD の「ONNX のモデル」）。

onnx と NumPy を使う。uv の一時の環境で動かす（PCHK-USRD）。モデルのグラフは次のとおりである。

    measurements（N × 4、float32）→ Sub(MEAN) → Div(SCALE) → Gemm(W1, B1, transB=1) → Relu → hidden
    → Gemm(W2, B2, transB=1) → Sigmoid → p_defect

FP16 のモデルは、標準化を float32 で計算した後に、値を float16 に変換する。重みは float16 で持ち、出力を float32 に
戻す。標準化を重みに畳み込むと、1 層目の重みと偏りが大きな値になり、float16 で桁落ちするからである（PCHK-SDD）。
"""
from pathlib import Path

import numpy as np
import onnx
from onnx import TensorProto, helper, numpy_helper
from onnx.reference import ReferenceEvaluator

from partcheck import mlp

OPSET = 21
IR_VERSION = 10
INPUT, STANDARDIZED, HIDDEN, OUTPUT = "measurements", "standardized", "hidden", "p_defect"


def initializers(model: mlp.Mlp, dtype: type) -> list[onnx.TensorProto]:
    arrays = {"W1": np.array(model.w1), "B1": np.array(model.b1), "W2": np.array([model.w2]),
              "B2": np.array([model.b2])}
    return [numpy_helper.from_array(a.astype(dtype), name) for name, a in arrays.items()]


def layers(source: str, sink: str) -> list[onnx.NodeProto]:
    return [helper.make_node("Gemm", [source, "W1", "B1"], ["z1"], transB=1),
            helper.make_node("Relu", ["z1"], [HIDDEN]),
            helper.make_node("Gemm", [HIDDEN, "W2", "B2"], ["z2"], transB=1),
            helper.make_node("Sigmoid", ["z2"], [sink])]


def standardization(mean: list[float], scale: list[float]) -> tuple[list[onnx.NodeProto], list[onnx.TensorProto]]:
    nodes = [helper.make_node("Sub", [INPUT, "MEAN"], ["centered"]),
             helper.make_node("Div", ["centered", "SCALE"], [STANDARDIZED])]
    values = {"MEAN": mean, "SCALE": scale}
    tensors = [numpy_helper.from_array(np.array(v, dtype=np.float32), name) for name, v in values.items()]
    return nodes, tensors


def build(model: mlp.Mlp, mean: list[float], scale: list[float], half: bool) -> onnx.ModelProto:
    """half が真なら FP16 の、偽なら FP32 のモデルを作る。"""
    nodes, tensors = standardization(mean, scale)
    dtype: type = np.float32
    if half:
        dtype = np.float16
        nodes += [helper.make_node("Cast", [STANDARDIZED], ["x16"], to=TensorProto.FLOAT16), *layers("x16", "p16"),
                  helper.make_node("Cast", ["p16"], [OUTPUT], to=TensorProto.FLOAT)]
    else:
        nodes += layers(STANDARDIZED, OUTPUT)
    graph = helper.make_graph(nodes, "part_check", [helper.make_tensor_value_info(INPUT, TensorProto.FLOAT, ["N", 4])],
                              [helper.make_tensor_value_info(OUTPUT, TensorProto.FLOAT, ["N", 1])],
                              tensors + initializers(model, dtype))
    proto = helper.make_model(graph, opset_imports=[helper.make_opsetid("", OPSET)], producer_name="partcheck")
    proto.ir_version = IR_VERSION
    onnx.checker.check_model(proto, full_check=True)
    return proto


def run(path: Path, x: np.ndarray) -> dict[str, np.ndarray]:
    """モデルを動かし、出力と、2 個の Gemm の入力を返す。

    キーは p（不良の確率、N × 1）、layer1（1 層目の Gemm の入力、N × 4）、hidden（隠れ層の活性、N × 12）である。
    Gemm の入力は、グラフの中間の値を読む。FP16 のモデルでは、Gemm の入力は float16 である。
    """
    first = next(node for node in onnx.load(str(path)).graph.node if node.op_type == "Gemm")
    session = ReferenceEvaluator(str(path))
    p, layer1, hidden = session.run([OUTPUT, first.input[0], HIDDEN], {INPUT: x.astype(np.float32)})
    return {"p": np.asarray(p, dtype=np.float32), "layer1": np.asarray(layer1), "hidden": np.asarray(hidden)}
