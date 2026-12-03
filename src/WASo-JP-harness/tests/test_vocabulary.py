"""society/vocabulary.py：禁止の語の置き換えが、漢語と複合動詞を壊さないこと。"""
import unittest

from society import vocabulary


class VocabularyTest(unittest.TestCase):
    def test_verbs_are_replaced_by_kango(self):
        self.assertEqual(vocabulary.convert("規則を決めた。値を確かめる。"), "規則を決定した。値を確認する。")

    def test_kango_with_prohibited_kanji_are_kept(self):
        for word in ("取消し", "不足する", "解消した", "引渡し", "見え消し版"):
            self.assertEqual(vocabulary.convert(word), word)

    def test_compound_verbs(self):
        self.assertEqual(vocabulary.convert("実体から数え直した数"), "実体から再計数した数")
        self.assertEqual(vocabulary.convert("問題として言い直し、"), "問題として言い換え、")
        self.assertEqual(vocabulary.convert("書き終えたら"), "記述を完了したら")

    def test_code_is_not_replaced(self):
        self.assertEqual(vocabulary.convert("`決める` を決める"), "`決める` を決定する")


if __name__ == "__main__":
    unittest.main()
