"""society/tools.py の MCP のツールの試験。Σ は一時のデータベースに作り、ツールは tools.call で呼ぶ。"""
import os
import tempfile
import unittest
from unittest import mock

import sigma

from society import store, tools

MAIN_AGENT = {"_agent": "o", "_session": sigma.SESSION}
WRITER = {"_agent": "W", "_session": sigma.SESSION}


def call(name, who=MAIN_AGENT, **args):
    return tools.call(name, dict(who, **args))


class ToolsTest(unittest.TestCase):
    def setUp(self):
        self.x = sigma.fresh()
        self.env = mock.patch.dict(os.environ, {"WASO_STATE_DIR": tempfile.mkdtemp()})
        self.env.start()

    def tearDown(self):
        self.env.stop()

    def test_call_needs_the_hook(self):
        with self.assertRaises(tools.ToolError):
            tools.call("waso_state", {})
        with self.assertRaises(tools.ToolError):
            call("waso_nothing")

    def test_restart_is_for_the_main_agent_with_a_reason(self):
        with self.assertRaises(tools.ToolError):
            call("waso_restart", WRITER, reason="x")
        with self.assertRaises(tools.ToolError):
            call("waso_restart", reason=" ")
        # 試験の Σ にある起動済みの job は、判定を終えたことにする
        for r in store.rows("SELECT id FROM jobs WHERE state = 'launched'"):
            store.update("jobs", r["id"], state="done")
        with mock.patch.object(tools.threading, "Timer") as timer:
            self.assertIn("終了する", call("waso_restart", reason="禁止の語の表を変更した"))
        timer.assert_called_once_with(tools.RESTART_DELAY, tools.exit_process)
        timer.return_value.start.assert_called_once()
        # 起動したエディターの job があると、判定の送信を打ち切らないように拒否する
        store.insert("jobs", session=sigma.SESSION, target="message", target_id=1, round=1, censor="N", state="launched")
        with self.assertRaises(tools.ToolError):
            call("waso_restart", reason="禁止の語の表を変更した")

    def test_start_registers_the_session(self):
        self.assertIn("目標：新しい目標", call("waso_start", goal="新しい目標"))
        with self.assertRaises(tools.ToolError):
            call("waso_start", WRITER, goal="x")

    def test_tasks(self):
        out = call("waso_task", title="作業 A")
        tid = int(out.split()[1])
        self.assertIn("完了", call("waso_done", task=tid, state="完了"))
        with self.assertRaises(tools.ToolError):
            call("waso_done", task=tid, state="保留")
        self.assertIn("作業中", call("waso_done", task=tid, state="作業中"))

    def test_compose(self):
        out = call("waso_compose", role="ライター", files=sigma.FILES, instruction="指示", task=self.x.t)
        self.assertIn('prompt="ctx:', out)
        with self.assertRaises(tools.ToolError):
            call("waso_compose", role="ライター", files=[{"path": "no/such.md", "stage": 2}], instruction="指示")

    def test_messages_and_status(self):
        out = call("waso_send", WRITER, content="本文です。", to="o")
        self.assertIn("検閲中", out)
        mid = int(out.split("：")[0].split()[1])
        self.assertIn("検閲中", call("waso_status", message=mid))
        self.assertIn("検閲中", call("waso_post", WRITER, content="記録です。"))
        with self.assertRaises(tools.ToolError):
            call("waso_report", WRITER, content="報告です。")
        with self.assertRaises(tools.ToolError):
            call("waso_send", WRITER, content="x", revises=999)
        with self.assertRaises(tools.ToolError):
            call("waso_status")

    def test_decide(self):
        self.assertIn("送信済み", call("waso_decide", message=self.x.mp, decision="approve"))
        store.update("messages", self.x.mp, state="確認待ち")
        self.assertIn("差戻し", call("waso_status", message=self.x.mp, decision="reject"))
        store.update("messages", self.x.mp, state="確認待ち")
        for who, decision in ((WRITER, "approve"), (MAIN_AGENT, "maybe")):
            with self.assertRaises(tools.ToolError):
                call("waso_decide", who, message=self.x.mp, decision=decision)

    def test_inbox(self):
        self.assertEqual(call("waso_inbox", WRITER), "新しいメッセージはない。")
        store.insert("messages", session=sigma.SESSION, snd="h", rcv="ライター-1", act="send", content="こんにちは",
                     state="送信済み", round=1, findings=[], delivered=0)
        self.assertIn("こんにちは", call("waso_inbox", WRITER))

    def test_review_and_rebut(self):
        with self.assertRaises(tools.ToolError):
            call("waso_review", WRITER)
        with self.assertRaises(tools.ToolError):
            call("waso_review", WRITER, paths=["docs/society/README.md"], kind="poem")
        with self.assertRaises(tools.ToolError):
            call("waso_review", WRITER, paths=["no/such.md"])
        self.assertIn("判定を待", call("waso_status", review=self.x.r) + "判定を待")
        out = call("waso_rebut", WRITER, review=self.x.r, fid="1-1", reason="引用がない。")
        self.assertIn("ジャッジを起動する", out)
        with self.assertRaises(tools.ToolError):
            call("waso_rebut", WRITER, review=self.x.r, fid="9-9", reason="x")

    def test_verdict_and_judgment_errors(self):
        with self.assertRaises(tools.ToolError):
            call("waso_verdict", WRITER, job=99999, findings=[])
        with self.assertRaises(tools.ToolError):
            call("waso_judgment", WRITER, rebuttal=99999, decision="認める", reason="x")

    def test_state_wait_and_rewrite(self):
        self.assertIn("ライター-1", call("waso_state"))
        with self.assertRaises(tools.ToolError):
            call("waso_wait", WRITER)
        self.assertIn("作業中のサブエージェント", call("waso_wait", seconds=1))
        self.assertIn("受け付けた", call("waso_rewrite", text="文です。"))
        self.assertIn("終わったサブエージェント：a", tools.wait_report(["a"], [], True))

    def test_stopped_agent_cannot_write(self):
        store.update("agents", "W", state="停止")
        with self.assertRaises(tools.ToolError):
            call("waso_post", WRITER, content="記録です。")


if __name__ == "__main__":
    unittest.main()
