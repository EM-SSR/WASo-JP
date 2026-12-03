"""society/flow.py の図とテキストの試験。"""
import time
import unittest

import sigma

from society import flow, store


class FlowTest(unittest.TestCase):
    def setUp(self):
        self.x = sigma.fresh()

    def test_empty_session(self):
        self.assertIn("まだエージェントがいない", flow.mermaid("none"))

    def test_mermaid_nests_children_and_draws_messages(self):
        store.update("agents", "W", context_id=self.x.c)
        store.insert("messages", session=sigma.SESSION, conv="c", snd="ライター-1", rcv="メインエージェント",
                     act="send", content="x", state="送信済み", round=1, findings=[])
        text = flow.mermaid(sigma.SESSION)
        self.assertIn("subgraph g_a_W", text)
        self.assertIn(f"ctx {self.x.c}", text)
        self.assertIn("-. \"", text)

    def test_text_counts_ended_editors(self):
        store.insert("agents", id="E9", session=sigma.SESSION, parent="W", role="エディター", name="エディター N-9",
                     state="終了", started=time.time())
        store.update("agents", "W", context_id=self.x.c)
        text = flow.text(sigma.SESSION)
        self.assertIn("終了：エディター 1 体", text)
        self.assertIn(f"ctx {self.x.c}", text)
        self.assertIn("## 終わっていないレビュー", text)

    def test_text_without_tasks(self):
        store.run("DELETE FROM tasks")
        store.run("DELETE FROM messages")
        store.run("DELETE FROM reviews")
        self.assertEqual(flow.text(sigma.SESSION).count("- なし"), 3)


if __name__ == "__main__":
    unittest.main()
