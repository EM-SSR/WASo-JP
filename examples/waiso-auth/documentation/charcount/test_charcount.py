"""取扱説明書 ../docs/usrd.qmd の例と終了の状態が、charcount の実際の動作と一致することを試験する。

試験の名前の末尾の番号は、../docs/syrs.qmd の要求の識別子 R-1〜R-5 である。
"""
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SAMPLES = HERE / "samples"


def run_charcount(*arguments):
    return subprocess.run([sys.executable, str(HERE / "charcount.py"), *arguments], cwd=SAMPLES,
                          capture_output=True, text=True, encoding="utf-8", check=False)


class CharcountTest(unittest.TestCase):
    def test_lines_and_chars_r1(self):
        done = run_charcount("greeting.txt")
        self.assertEqual((done.returncode, done.stdout), (0, "2\t9\tgreeting.txt\n"))

    def test_lines_only_r2(self):
        done = run_charcount("-l", "greeting.txt")
        self.assertEqual((done.returncode, done.stdout), (0, "2\tgreeting.txt\n"))

    def test_chars_only_r2(self):
        done = run_charcount("-c", "greeting.txt")
        self.assertEqual((done.returncode, done.stdout), (0, "9\tgreeting.txt\n"))

    def test_unreadable_files_r3(self):
        done = run_charcount("greeting.txt", "missing.txt", "broken.txt")
        self.assertEqual((done.returncode, done.stdout), (1, "2\t9\tgreeting.txt\n"))
        self.assertIn("charcount: missing.txt:", done.stderr)
        self.assertIn("charcount: broken.txt:", done.stderr)

    def test_usage_error_r4(self):
        done = run_charcount("-l", "-c", "greeting.txt")
        self.assertEqual((done.returncode, done.stdout), (2, ""))
        self.assertIn("usage: charcount", done.stderr)

    def test_no_file_r4(self):
        done = run_charcount()
        self.assertEqual(done.returncode, 2)


if __name__ == "__main__":
    unittest.main()
