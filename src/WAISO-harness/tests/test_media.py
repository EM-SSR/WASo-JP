"""エディターとジャッジに渡す画像、音声、動画の形（WASo-JP harness の society/media.py）を確かめる。

ffmpeg で作った音声と動画、Pillow で作った画像、文字の SVG を使う。ffmpeg と Chromium の headless shell が必要である。
"""
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from society import REPO, media


class Media(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        (REPO / ".work").mkdir(exist_ok=True)
        cls.tmp = Path(tempfile.mkdtemp(dir=REPO / ".work"))
        ff = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"]
        subprocess.run(ff + ["-f", "lavfi", "-i", "sine=frequency=1000:duration=2", str(cls.tmp / "tone.wav")], check=True)
        subprocess.run(ff + ["-f", "lavfi", "-i", "testsrc=size=320x240:rate=10:duration=2", "-f", "lavfi",
                             "-i", "sine=duration=2", "-shortest", "-pix_fmt", "yuv420p", str(cls.tmp / "clip.mp4")], check=True)
        from PIL import Image

        Image.new("RGB", (40, 20), "red").save(cls.tmp / "red.png")
        (cls.tmp / "box.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" width="100" height="50">'
                                         '<rect width="100" height="50" fill="navy"/></svg>', encoding="utf-8")

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def rel(self, name):
        return (self.tmp / name).relative_to(REPO).as_posix()

    def test_image_is_passed_as_is(self):
        shown, _ = media.views(self.rel("red.png"))
        self.assertEqual([p.name for p, _ in shown], ["red.png"])
        self.assertTrue(media.is_binary(self.rel("red.png")))

    def test_audio_has_pictures_and_loudness(self):
        shown, notes = media.views(self.rel("tone.wav"))
        self.assertEqual(sorted(p.name for p, _ in shown), ["spectrogram.png", "waveform.png"])
        self.assertTrue(all(p.stat().st_size > 0 for p, _ in shown))
        self.assertTrue(any(n.startswith("統合ラウドネス") for n in notes))
        self.assertTrue(any(n.startswith("true-peak") for n in notes))

    def test_video_has_frames_and_sound(self):
        shown, notes = media.views(self.rel("clip.mp4"))
        names = [p.name for p, _ in shown]
        self.assertEqual(len([n for n in names if n.startswith("frame-")]), media.FRAMES)
        self.assertIn("spectrogram.png", names)
        self.assertTrue(notes[0].startswith("長さ"))

    def test_svg_keeps_text_and_adds_rendering(self):
        text = media.readable(self.rel("box.svg"))
        self.assertIn("<svg", text)
        self.assertIn("render-desktop.png", text)
        self.assertIn("render-mobile.png", text)

    def test_binary_has_no_text_for_strong_rules(self):
        from society import censor

        self.assertEqual(censor.review_text(self.rel("tone.wav")), "")
        self.assertIn("Read で開いて", media.readable(self.rel("tone.wav")))


if __name__ == "__main__":
    unittest.main()
