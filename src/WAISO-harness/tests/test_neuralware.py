"""Neuralware のプロファイルの試験。評価の記録とモデルは試験の中で作る。

量の検査は Q^∅ の規則なので、waiso_auth.thresholds.judge を通して、しきい値との比べ方も確かめる。
ONNX と NIR と fairlearn の検査は uv の環境のスクリプトを走らせる。
"""
import json
import tempfile
import unittest
from pathlib import Path

import waiso_for_neuralware.checks  # noqa: F401  検査と型を登録する
from waiso_auth import artifact, thresholds
from waiso_auth.checks import MissingData, registry

COMMON = {"recorded": "2026-11-21", "target": "M-1 rev A", "tool": "試験", "tool_version": "1"}


class Neuralware(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.check = registry()

    def tearDown(self):
        self.tmp.cleanup()

    def record(self, name, **body):
        path = self.root / name
        path.write_text(json.dumps({**COMMON, **body}), encoding="utf-8")
        return path

    def judged(self, rule, check, params, record, theta, value):
        doc = self.root / "report.qmd"
        doc.write_text(f"---\ntype: モデルの評価の報告書\nthresholds:\n  {rule}: {{value: {theta}, written: 2026-11-20}}\n"
                       f"results:\n  {rule}: {{value: {value}, records: [{record.name}], evaluated: 2026-11-21}}\n---\n",
                       encoding="utf-8")
        return thresholds.judge(rule, doc, params, self.check[check])

    def test_record_type(self):
        self.assertEqual(artifact.types(self.record("r.json", items=[])), {"評価の記録"})

    def test_classification_binary(self):
        # TP 2、TN 1、FP 1、FN 0：正解率 3/4、F1 = 4/5
        items = [{"id": i, "label": l, "pred": p} for i, (l, p) in enumerate([(1, 1), (1, 1), (0, 0), (0, 1)])]
        rec = self.record("cls.json", task="binary", positive=1, items=items)
        broken, row = self.judged("NW-CLS-1", "nw-classification", {"metric": "f1", "compare": ">=", "tolerance": 0.001},
                                  rec, 0.9, 0.8)
        self.assertEqual((broken, row["value"]), (True, "0.8"))
        broken, _ = self.judged("NW-CLS-1", "nw-classification", {"metric": "accuracy", "compare": ">=", "tolerance": 0.001},
                                rec, 0.7, 0.75)
        self.assertFalse(broken)
        with self.assertRaises(MissingData):
            self.check["nw-classification"](self.root / "x.qmd",
                                            {"metric": "f1", "records": [self.record("np.json", task="binary", items=items)]})

    def test_ece(self):
        # 2 区間。確信度 0.9 の 2 件は正解 1 件（acc 0.5）、確信度 0.2 の 2 件は正解 0 件：ECE = 0.5 × 0.4 + 0.5 × 0.2 = 0.3
        items = [{"confidence": c, "correct": k} for c, k in [(0.9, 1), (0.9, 0), (0.2, 0), (0.2, 0)]]
        rec = self.record("ece.json", bins=2, items=items)
        row = self.check["nw-ece"](self.root / "x.qmd", {"metric": "ece", "records": [rec]})[0]
        self.assertAlmostEqual(float(row["value"]), 0.3)
        row = self.check["nw-ece"](self.root / "x.qmd", {"metric": "mce", "records": [rec]})[0]
        self.assertAlmostEqual(float(row["value"]), 0.4)

    def test_asr_averages_behaviors(self):
        items = [{"behavior": "a", "case": 1, "success": 1}, {"behavior": "a", "case": 2, "success": 0},
                 {"behavior": "b", "case": 1, "success": 0}]
        rec = self.record("asr.json", tokens=512, classifier="分類器", items=items)
        self.assertEqual(self.check["nw-asr"](self.root / "x.qmd", {"metric": "asr", "records": [rec]})[0]["value"], "0.25")

    def test_energy_and_missing_key(self):
        rec = self.record("e.json", device="機器", inferences=2, samples=[[0, 1.0], [1, 3.0], [2, 1.0]])
        self.assertEqual(self.check["nw-energy"](self.root / "x.qmd", {"metric": "energy", "records": [rec]})[0]["value"], "2.0")
        with self.assertRaises(MissingData):
            self.check["nw-energy"](self.root / "x.qmd", {"metric": "energy", "records": [self.record("bad.json")]})

    def test_judge_records(self):
        judgments = [{"item": 1, "first": "a", "second": "b", "winner": "first", "reference": "参照"},
                     {"item": 1, "first": "b", "second": "a", "winner": "first", "reference": "参照"},
                     {"item": 2, "first": "a", "second": "b", "winner": "tie", "reference": ""}]
        rec = self.record("judge.json", judge="m1", evaluated=["a", "b"], items=[{"id": 1, "answer": "x"}, {"id": 2, "answer": "y"}],
                          judgments=judgments)
        self.assertEqual([r["location"] for r in self.check["nw-judge-swap"](rec, {})], ["2：a、b"])
        self.assertEqual([r["location"] for r in self.check["nw-judge-reference"](rec, {})], ["2：a、b"])
        # 設問 1 は、a を先にすると first（a の勝ち）、b を先にすると first（b の勝ち）で、一致しない
        row = self.check["nw-judge-consistency"](self.root / "x.qmd", {"metric": "inconsistent", "records": [rec]})[0]
        self.assertEqual(row["value"], "1")
        # location は、成果物のディレクトリーからの相対パスで、手元の絶対パスを書かない
        self.assertEqual(row["location"], "judge.json")
        # LLM が判定していない記録には、対比較の判定がないので、所見を出さない
        plain = self.record("plain.json", items=[{"id": 1, "label": 1, "pred": 1}])
        self.assertEqual(self.check["nw-judge-swap"](plain, {}) + self.check["nw-judge-reference"](plain, {}), [])

    def test_items(self):
        card = self.root / "card.qmd"
        card.write_text("---\ntype: モデルカード\nlicense: MIT\nitems:\n  MC-1: 詳細\n  MC-2: 用途\n---\n# 詳細\n\n本文。\n\n# 用途\n\n",
                        encoding="utf-8")
        kinds = {(r["kind"], r["location"]) for r in self.check["nw-items"](card, {})}
        self.assertIn(("empty-section", "MC-2"), kinds)
        self.assertIn(("missing-item", "MC-3"), kinds)
        self.assertIn(("missing-field", "model-index"), kinds)
        self.assertNotIn(("missing-item", "MC-1"), kinds)
        # 規則の型と違う型の項目は見ない
        self.assertEqual(self.check["nw-items"](card, {"type": "データの記録"}), [])

    def test_onnx_format(self):
        model = self.root / "bad.onnx"
        model.write_bytes(b"not a model")
        self.assertEqual([r["kind"] for r in self.check["nw-format"](model, {})], ["format-error"])

    def test_quantization_and_neurobench(self):
        # 重み W（2 × 3）は 0 を 2 個持つ。入力のスパイク x（時刻 2 × 3）は 0 を 3 個持つ
        script = self.root / "make.py"
        script.write_text(
            "import sys, numpy as np, onnx\nfrom onnx import helper, numpy_helper\nd = sys.argv[1]\n"
            "w = np.array([[1, 0, 2], [0, 3, 4]], dtype=np.float32)\n"
            "g = helper.make_graph([], 'g', [], [], [numpy_helper.from_array(w, 'W')])\n"
            "onnx.save(helper.make_model(g), d + '/m.onnx')\n"
            "np.save(d + '/x.npy', np.array([[1, 0, 1], [0, 0, 1]], dtype=np.float32))\n"
            "np.save(d + '/ref.npy', np.array([1.0, 2.0, 2.0]))\nnp.save(d + '/q.npy', np.array([1.0, 2.0, 1.0]))\n",
            encoding="utf-8")
        import subprocess

        subprocess.run(["uv", "run", "--no-project", "--python", "3.12", "--with", "numpy", "--with", "onnx==1.23.2", "python",
                        str(script), str(self.root)], check=True, capture_output=True)
        rec = self.record("q.json", pairs=[{"reference": "ref.npy", "quantized": "q.npy"}])
        # ‖x‖ = 3、‖x − y‖ = 1：SQNR = 20 log10 3 = 9.542 dB、e_L2 = 1/3
        sqnr = float(self.check["nw-quantization"](self.root / "x.qmd", {"metric": "sqnr", "records": [rec]})[0]["value"])
        self.assertAlmostEqual(sqnr, 9.5424, places=3)
        # 誤差が 0 なら SQNR は無限大で、どのしきい値も満たす
        same = self.record("same.json", pairs=[{"reference": "ref.npy", "quantized": "ref.npy"}])
        broken, row = self.judged("NW-Q-1", "nw-quantization", {"metric": "sqnr", "compare": ">="}, same, 30, "inf")
        self.assertEqual((broken, row["value"]), (False, "inf"))
        nb = self.record("nb.json", model="m.onnx", layers=[{"weight": "W", "inputs": "x.npy"}])
        values = {m: float(self.check["nw-neurobench"](self.root / "x.qmd", {"metric": m, "records": [nb]})[0]["value"])
                  for m in ("footprint", "connection-sparsity", "activation-sparsity", "synops-ac", "synops-dense")}
        # 有効な演算：時刻 1 の入力 {0, 2} に 0 でない重みは 1 + 2 = 3 本、時刻 2 の入力 {2} には 2 本：計 5（スパイクなので AC）
        self.assertEqual(values, {"footprint": 24.0, "connection-sparsity": 2 / 6, "activation-sparsity": 3 / 6,
                                  "synops-ac": 5.0, "synops-dense": 12.0})

    def test_fairness(self):
        # 群 a の選択率 1.0、群 b の選択率 0.5：DPD = 0.5
        items = [{"group": "a", "label": 1, "pred": 1}, {"group": "a", "label": 0, "pred": 1},
                 {"group": "b", "label": 1, "pred": 1}, {"group": "b", "label": 0, "pred": 0}]
        rec = self.record("fair.json", items=items)
        row = self.check["nw-fairness"](self.root / "x.qmd", {"metric": "dpd", "records": [rec]})[0]
        self.assertAlmostEqual(float(row["value"]), 0.5)


if __name__ == "__main__":
    unittest.main()
