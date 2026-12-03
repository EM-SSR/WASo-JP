"""society/media.py の、画像、音声、動画を読める形にする処理の試験。ffmpeg と Chromium の呼び出しは置き換える。"""
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from society import media

LOUDNESS = "Summary:\n  I: -23.0 LUFS\n  LRA: 5.0 LU\n  Peak: -1.5 dBFS\n"


def fake_run(args):
    """ffmpeg と Chromium の代わり。出力のファイルの引数があれば、そのファイルを作る。"""
    for a in args:
        if a.startswith("--screenshot="):
            Path(a.split("=", 1)[1]).write_bytes(b"png")
    if args[-1].endswith(".png"):
        Path(args[-1].replace("%02d", "01")).write_bytes(b"png")
    return SimpleNamespace(stderr="Duration: 00:00:08.00, Audio: pcm\n" + LOUDNESS)


class MediaTest(unittest.TestCase):
    def setUp(self):
        self.repo = Path(tempfile.mkdtemp())
        for name in ("a.png", "b.svg", "c.wav", "d.mp4"):
            (self.repo / name).write_text("<svg/>" if name.endswith(".svg") else "x", encoding="utf-8")
        self.patches = [mock.patch.object(media, "REPO", self.repo), mock.patch.object(media, "OUT", self.repo / "out"),
                        mock.patch.object(media, "_run", side_effect=fake_run),
                        mock.patch.object(media.shutil, "which", return_value="ffmpeg"),
                        mock.patch.dict(sys.modules, {"faster_whisper": None})]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in self.patches:
            p.stop()

    def test_kinds(self):
        self.assertTrue(media.is_binary("a.PNG"))
        self.assertTrue(media.is_media("b.svg"))
        self.assertFalse(media.is_media("c.md"))

    def test_image_is_shown_as_is(self):
        self.assertIn("a.png（画像）", media.readable("a.png"))

    def test_svg_without_chromium(self):
        with mock.patch.object(media, "_chrome", return_value=None):
            text = media.readable("b.svg")
        self.assertTrue(text.startswith("<svg/>"))
        self.assertIn("headless shell が見つからない", text)

    def test_svg_with_chromium(self):
        with mock.patch.object(media, "_chrome", return_value=Path("chrome.exe")):
            self.assertIn("render-desktop.png", media.readable("b.svg"))

    def test_audio_values(self):
        text = media.readable("c.wav")
        for words in ("スペクトログラム", "統合ラウドネス：-23.0", "true-peak：-1.5", "faster-whisper"):
            self.assertIn(words, text)

    def test_video_frames_and_sound(self):
        text = media.readable("d.mp4")
        self.assertIn("場面 1", text)
        self.assertIn("長さ：8.0 秒", text)

    def test_without_ffmpeg(self):
        with mock.patch.object(media.shutil, "which", return_value=None):
            self.assertIn("ffmpeg が見つからない", media.readable("c.wav"))

    def test_chrome_search(self):
        with mock.patch.object(media, "CHROME", self.repo / "none"):
            self.assertIsNone(media._chrome())

    def test_transcript_with_a_model(self):
        model = mock.MagicMock()
        model.return_value.transcribe.return_value = ([SimpleNamespace(text=" こんにちは")], None)
        with mock.patch.dict(sys.modules, {"faster_whisper": SimpleNamespace(WhisperModel=model)}):
            self.assertEqual(media._transcript("c.wav"), ["書き起こし：こんにちは"])


if __name__ == "__main__":
    unittest.main()
