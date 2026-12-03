"""Design の検査 K'_Design と、成果物の型 Y_Design。読み込むと waiso_auth に登録する。

型は design/formalization.md「成果物の形式」の式で決める。拡張子が .tokens.json のトークンは、Path.suffix が .json なので、
.json に名前で型を決める関数を登録する。
"""
from waiso_auth import artifact
from waiso_auth.checks import register
from waiso_for_design import DOMAIN
from waiso_for_design.checks import (
    audio,
    color_difference,
    contrast,
    layout,
    report_items,
    tokens_syntax,
)

register({"contrast": contrast.check, "spacing": layout.spacing, "target": layout.target,
          "color-difference": color_difference.check, "loudness": audio.loudness, "true-peak": audio.true_peak,
          "tokens-syntax": tokens_syntax.check, "report-items": report_items.check}, DOMAIN)


def _json(path):
    return {"トークン"} if str(path).lower().endswith(".tokens.json") else set()



artifact.register({".json": artifact.Detector(_json, {"トークン"}), ".tokens": {"トークン"}, ".svg": {"ベクター画像"}, ".css": {"スタイルシート"},
                   ".html": {"画面"}, ".htm": {"画面"}, ".png": {"ラスター画像"}, ".wav": {"音声"}}, DOMAIN)
artifact.register_types({"評価の報告書", "利用の状況の記述", "ユーザーの要求", "検査の結果の記録"}, DOMAIN)
