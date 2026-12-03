"""Neuralware の検査 K'_NW と、成果物の型 Y_NW。読み込むと waiso_auth に登録する。

Neuralware の審査は、祖先の Software の検査と型も使う（決定 38）。その和は waiso_auth.artifact.lineage が決める。
"""
from waiso_auth import artifact
from waiso_auth.checks import register
from waiso_for_neuralware import DOMAIN, records
from waiso_for_neuralware.checks import artifacts, judges, metrics

register({"nw-format": artifacts.nw_format, "nw-items": artifacts.nw_items, "nw-judge-swap": judges.swap,
          "nw-judge-reference": judges.reference, "nw-judge-consistency": judges.consistency,
          "nw-classification": metrics.classification, "nw-ece": metrics.ece, "nw-asr": metrics.asr,
          "nw-fairness": metrics.fairness, "nw-quantization": metrics.quantization, "nw-ratio": metrics.ratio,
          "nw-robustness": metrics.robustness, "nw-neurobench": metrics.neurobench, "nw-energy": metrics.energy}, DOMAIN)


def _record(path):
    return {"評価の記録"} if records.is_record(path) else set()



# NNEF のモデルは、graph.nnef とテンソルのファイルを持つディレクトリーで、graph.nnef を成果物のファイルにする
artifact.register({".onnx": {"モデル"}, ".nir": {"モデル"}, ".nnef": {"モデル"}, ".json": artifact.Detector(_record, {"評価の記録"})}, DOMAIN)
artifact.register_types({"獲得した知識の記述", "データの記録", "モデルカード", "モデルの評価の報告書", "レッドチーミングの報告書",
                         "リスク管理の記述", "影響評価", "技術ドキュメント", "継続的妥当性確認の記録"}, DOMAIN)
