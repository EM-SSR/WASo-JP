"""Design のプロファイルの試験。成果物は試験の中で作る。WAV と PNG は標準のライブラリー（wave、zlib）で書く。

色、音声、PNG、画面の検査は uv の環境のスクリプトを走らせる。画面と SVG の検査は、Playwright の Chromium と npm が必要である。
"""
import json
import math
import shutil
import struct
import tempfile
import unittest
import wave
import zlib
from pathlib import Path

import waiso_for_design.checks  # noqa: F401  検査と型を登録する
from waiso_auth import artifact
from waiso_auth.checks import registry

TOKENS = {
    "$extensions": {"org.waiso": {"thresholds": {"deltaE00-distinct": 40, "deltaE00-match": 2}}},
    "color": {"$type": "color",
              "bg": {"$value": {"colorSpace": "srgb", "components": [1, 1, 1]}},
              "muted": {"$value": {"colorSpace": "srgb", "components": [0.4667, 0.4667, 0.4667]},
                        "$extensions": {"org.waiso": {"contrast": [{"against": "{color.bg}", "use": "text"},
                                                                   {"against": "{color.bg}", "use": "large-text"}],
                                                      "distinct": [{"from": "{color.bg}"}]}}},
              "alias": {"$value": "{color.missing}"},
              "bad": {"$value": {"colorSpace": "cmyk", "components": [0, 0, 0, 1]}}},
    "size": {"small": {"$type": "dimension", "$value": {"value": 4, "unit": "pt"}}},
}


def write_png(path, size, fill, box, fg):
    raw = b"".join(b"\x00" + b"".join(bytes(fg if box[0] <= x < box[0] + box[2] and box[1] <= y < box[1] + box[3]
                                            else fill) + b"\xff" for x in range(size)) for y in range(size))

    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data))

    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0))
                     + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))


def write_tone(path, amplitude, seconds=2.0, rate=48000):
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(rate)
        samples = (int(amplitude * 32767 * math.sin(2 * math.pi * 1000 * i / rate)) for i in range(int(seconds * rate)))
        w.writeframes(b"".join(struct.pack("<hh", s, s) for s in samples))


class Design(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.check = registry()

    def tearDown(self):
        self.tmp.cleanup()

    def tokens(self):
        path = self.root / "brand.tokens.json"
        path.write_text(json.dumps(TOKENS), encoding="utf-8")
        return path

    def test_types(self):
        self.assertEqual(artifact.types(self.tokens()), {"トークン"})
        self.assertEqual(artifact.types(self.root / "a.json"), set())

    def test_tokens_syntax(self):
        rows = self.check["tokens-syntax"](self.tokens(), {})
        self.assertEqual(sorted((r["kind"], r["location"]) for r in rows),
                         [("color", "color.bad"), ("reference", "color.alias"), ("unit", "size.small")])

    def test_contrast_tokens(self):
        # #777777 と白の κ は 4.478：text（4.5）は違反、large-text（3）は合格
        rows = self.check["contrast"](self.tokens(), {"thresholds": {"text": 4.5, "large-text": 3}})
        self.assertEqual([(r["kind"], r["value"]) for r in rows], [("contrast", "4.478、text")])

    def test_color_difference(self):
        # 白と #777777 の ΔE00 は 36.48。distinct のしきい値 40 より小さいので違反
        rows = self.check["color-difference"](self.tokens(), {})
        self.assertEqual([(r["kind"], r["value"].split("、")[0]) for r in rows], [("too-close", "36.4840")])

    def test_loudness_and_true_peak(self):
        # −10 dBFS の 1 kHz の正弦波（2 チャンネル）は −10.0 LUFS、true-peak は −10.0 dBTP
        loud, quiet = self.root / "loud.wav", self.root / "quiet.wav"
        write_tone(loud, 0.316)
        write_tone(quiet, 0.0316)
        self.assertEqual([r["kind"] for r in self.check["loudness"](loud, {})], ["loudness"])
        self.assertEqual(self.check["true-peak"](loud, {}), [])
        # −30 dBFS は −30.0 LUFS で、−23.0 ± 1.0 の外にある
        self.assertEqual([r["value"] for r in self.check["loudness"](quiet, {})], ["-30.00"])

    def test_contrast_png_with_report(self):
        write_png(self.root / "label.png", 20, (255, 255, 255), (5, 5, 10, 10), (0x77, 0x77, 0x77))
        (self.root / "evaluation.qmd").write_text(
            "---\ntype: 評価の報告書\ntargets: [label.png]\nregions:\n  - path: label.png\n    regions:\n"
            "      - {id: r1, box: [2, 2, 16, 16], fg: '#777777', use: text}\n---\n", encoding="utf-8")
        rows = self.check["contrast"](self.root / "label.png", {"thresholds": {"text": 4.5}})
        self.assertEqual([(r["location"], r["value"]) for r in rows], [("r1", "4.478、text")])

    def test_report_items(self):
        report = self.root / "evaluation.qmd"
        report.write_text("---\ntype: 評価の報告書\ntargets: [{path: gone.png, sha256: x}]\nmethod: 観察\n---\n", encoding="utf-8")
        kinds = sorted(r["kind"] + ":" + r["location"] for r in self.check["report-items"](report, {}))
        self.assertEqual(kinds, ["missing-field:checks", "missing-field:context", "missing-field:ratings",
                                 "missing-field:requirements", "missing-target:gone.png"])

    def test_report_in_child_directory_and_zero_digest(self):
        # 報告書を docs/ に置いても、成果物の親のディレクトリーの子なので見付ける。sha256 が 0 でも比べる
        (self.root / "label.png").write_bytes(b"x")
        (self.root / "docs").mkdir()
        report = self.root / "docs" / "evaluation.qmd"
        report.write_text("---\ntype: 評価の報告書\ntargets: [{path: ../label.png, sha256: 0}]\n---\n", encoding="utf-8")
        from waiso_for_design import reports

        self.assertIsNotNone(reports.evaluation(self.root / "label.png"))
        kinds = [r["kind"] for r in self.check["report-items"](report, {})]
        self.assertIn("stale-target", kinds)


@unittest.skipIf(shutil.which("npm") is None, "npm がない")
class Screens(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "style.css").write_text(
            "body { background: #ffffff; color: #777777; font: 16px sans-serif; }\n"
            ".box { height: 30px; overflow: hidden; width: 150px; }\n"
            ".tiny { width: 12px; height: 12px; border: 1px solid #eeeeee; background: #ffffff; appearance: none; }\n",
            encoding="utf-8")
        (self.root / "screen.html").write_text(
            '<!doctype html><html lang="ja"><head><meta charset="utf-8"><title>試験</title>'
            '<link rel="stylesheet" href="style.css"></head><body><p>薄い灰色の文字</p>'
            '<div class="box">一行に収まる短い文</div><button class="tiny" aria-label="閉じる"></button><button class="tiny" aria-label="開く"></button></body></html>',
            encoding="utf-8")
        (self.root / "icon.svg").write_text(
            '<svg xmlns="http://www.w3.org/2000/svg" width="200" height="60"><rect width="200" height="60" fill="#ffffff"/>'
            '<text x="10" y="35" font-size="16" fill="#999999">ラベル</text></svg>', encoding="utf-8")
        self.check = registry()

    def tearDown(self):
        self.tmp.cleanup()

    def test_page(self):
        html = self.root / "screen.html"
        aa = self.check["contrast"](html, {"thresholds": {"text": 4.5, "large-text": 3}})
        nontext = self.check["contrast"](html, {"thresholds": {"non-text": 3}})
        self.assertEqual([r["value"] for r in aa], ["4.478、text"])
        self.assertEqual([r["value"].split("、")[1] for r in nontext], ["non-text", "non-text"])
        self.assertEqual([r["kind"] for r in self.check["target"](html, {})], ["target-size"])
        # 9 文字（144 px）は 150 px に収まるが、字間 0.12 em を足すと折り返し、30 px の箱からはみ出す
        self.assertEqual([r["kind"] for r in self.check["spacing"](html, {})], ["clipped"])

    def test_stylesheet_uses_pages(self):
        rows = self.check["contrast"](self.root / "style.css", {"thresholds": {"text": 4.5}})
        self.assertEqual([r["path"] for r in rows], [str(self.root / "style.css")])

    def test_svg(self):
        rows = self.check["contrast"](self.root / "icon.svg", {"thresholds": {"text": 4.5}})
        self.assertEqual([r["value"] for r in rows], ["2.849、text"])


if __name__ == "__main__":
    unittest.main()
