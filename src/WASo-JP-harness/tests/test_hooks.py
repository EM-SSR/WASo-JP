"""society/hooks.py のフックのイベントの処理の試験。Σ は一時のデータベースに作り、イベントは hooks.handle に入れる。"""
import tempfile
import time
import unittest
from pathlib import Path

import sigma

from society import hooks, store

GOOD = "本文の段落です。"


def event(name, agent="o", **values):
    return hooks.handle(dict({"session_id": sigma.SESSION, "hook_event_name": name, "agent_id": agent}, **values))


def pre(tool, ti, agent="o"):
    return event("PreToolUse", agent, tool_name=tool, tool_input=ti)


def decision(out):
    return out.get("hookSpecificOutput", {}).get("permissionDecision")


class LaunchTest(unittest.TestCase):
    def setUp(self):
        self.x = sigma.fresh()

    def launch(self, kind, token):
        return pre("Agent", {"subagent_type": kind, "prompt": token, "description": "d"})

    def test_writer(self):
        self.assertEqual(decision(self.launch("waso-writer", f"ctx:{self.x.c}")), "allow")
        self.assertEqual(decision(self.launch("waso-writer", f"ctx:{self.x.c}")), "deny")
        self.assertEqual(decision(self.launch("general-purpose", "x")), "deny")
        self.assertEqual(decision(self.launch("waso-writer", "job:1")), "deny")

    def test_editor_and_judge(self):
        self.assertEqual(decision(self.launch("waso-censor", f"job:{self.x.jobs[1]}")), "allow")
        self.assertEqual(decision(self.launch("waso-censor", f"job:{self.x.jobs[1]}")), "deny")
        out = self.launch("waso-judge", f"rebut:{self.x.rho}")
        self.assertEqual(decision(out), "allow")
        self.assertIn("rebuttal は", out["hookSpecificOutput"]["updatedInput"]["prompt"])
        self.assertEqual(decision(self.launch("waso-judge", "rebut:99999")), "deny")

    def test_post_binds_the_agent(self):
        out = self.launch("waso-censor", f"job:{self.x.jobs[2]}")
        prompt = out["hookSpecificOutput"]["updatedInput"]["prompt"]
        post = event("PostToolUse", tool_name="Agent", tool_input={"subagent_type": "waso-censor", "prompt": prompt},
                     tool_response={"agentId": "E2"})
        self.assertIn("管理システムに届いた", post["hookSpecificOutput"]["updatedToolOutput"])
        self.assertEqual(store.one("SELECT job_id FROM agents WHERE id = 'E2'")["job_id"], self.x.jobs[2])

    def test_subagent_start_takes_the_oldest_launch(self):
        self.launch("waso-censor", f"job:{self.x.jobs[1]}")
        event("SubagentStart", "E3", agent_type="waso-censor")
        self.assertEqual(store.one("SELECT name FROM agents WHERE id = 'E3'")["name"], f"エディター N-{self.x.jobs[1]}")
        self.assertEqual(event("SubagentStart", "E4", agent_type="other"), {})

    def test_stale_launch(self):
        self.assertTrue(hooks.stale(sigma.SESSION, "job", 99999))
        self.launch("waso-censor", f"job:{self.x.jobs[1]}")
        self.assertFalse(hooks.stale(sigma.SESSION, "job", self.x.jobs[1]))


class PreToolTest(unittest.TestCase):
    def setUp(self):
        self.x = sigma.fresh()

    def test_send_message_and_protected_files(self):
        self.assertEqual(decision(pre("SendMessage", {"to": "x", "message": "y"})), "deny")
        self.assertEqual(decision(pre("Write", {"file_path": "D:/x/.claude/settings.json", "content": "{}"}, "W")), "deny")
        self.assertEqual(decision(pre("Bash", {"command": "echo x > .claude/settings.json"}, "W")), "deny")
        self.assertEqual(pre("Bash", {"command": "ls"}, "W"), {})

    def test_strong_rules_before_sending(self):
        out = pre("mcp__waso__waso_send", {"content": "確かめる。", "to": "o"}, "W")
        self.assertEqual(decision(out), "deny")
        out = pre("mcp__waso__waso_send", {"content": GOOD, "to": "o"}, "W")
        self.assertEqual(out["hookSpecificOutput"]["updatedInput"]["_agent"], "W")

    def test_rewrite(self):
        self.assertEqual(decision(pre("mcp__waso__waso_rewrite", {"text": "This is English."})), "deny")
        self.assertEqual(decision(pre("mcp__waso__waso_rewrite", {"text": "確認いたしました。"})), "allow")

    def test_config_is_refused(self):
        self.assertEqual(event("ConfigChange")["decision"], "block")

    def test_unregistered_session(self):
        out = hooks.handle({"session_id": "other", "hook_event_name": "PreToolUse", "tool_name": "Bash",
                            "tool_input": {"command": "ls"}})
        self.assertEqual(out, {})


class PostToolTest(unittest.TestCase):
    def setUp(self):
        self.x = sigma.fresh()

    def test_strong_rules_after_editing_documents(self):
        path = Path(tempfile.mkdtemp()) / "a.md"
        path.write_text("確かめる。\n", encoding="utf-8")
        out = event("PostToolUse", "W", tool_name="Write", tool_input={"file_path": str(path)})
        self.assertIn("強いルールの指摘", out["hookSpecificOutput"]["additionalContext"])
        out = event("PostToolUse", "W", tool_name="Write", tool_input={"file_path": str(path) + ".missing.md"})
        self.assertEqual(out, {})

    def test_inbox_notes_for_the_main_agent(self):
        store.insert("instructions", session=sigma.SESSION, text="人間の指示", state="queued")
        out = event("PostToolUse", tool_name="Read", tool_input={})
        text = out["hookSpecificOutput"]["additionalContext"]
        self.assertIn("人間の指示", text)
        self.assertIn("確認待ち", text)


class StopTest(unittest.TestCase):
    def setUp(self):
        self.x = sigma.fresh()

    def test_stop_is_blocked_until_granted(self):
        # 1 回目は、まだ知らせていない確認待ちのメッセージを返す
        self.assertIn("確認待ち", event("Stop", last_assistant_message="作業を終えさせていただきました。")["reason"])
        out = event("Stop", last_assistant_message="作業を終えさせていただきました。")
        self.assertEqual(out["decision"], "block")
        for words in ("作業中のサブエージェント", "閉じていないタスク", "エディターの job", "承認された報告"):
            self.assertIn(words, out["reason"])
        store.run("UPDATE sessions SET grant_stop = 1 WHERE id = ?", sigma.SESSION)
        self.assertEqual(event("Stop"), {})

    def test_approved_report(self):
        store.insert("reports", session=sigma.SESSION, msg_id=1, text="報告の 文")
        self.assertTrue(hooks.approved(sigma.SESSION, "報告の文"))
        self.assertEqual(event("MessageDisplay", content="報告の文"), {})
        self.assertIn("displayContent", event("MessageDisplay", content="ほかの文")["hookSpecificOutput"])
        self.assertEqual(event("MessageDisplay", "W", content="x"), {})

    def test_prompt_resets_the_grant_and_notices_end_agents(self):
        store.run("UPDATE sessions SET grant_stop = 1 WHERE id = ?", sigma.SESSION)
        event("UserPromptSubmit", prompt="次の指示")
        self.assertEqual(store.one("SELECT grant_stop FROM sessions WHERE id = ?", sigma.SESSION)["grant_stop"], 0)
        event("UserPromptSubmit", prompt="<task-notification><task-id>W</task-id> <status>completed</status>")
        self.assertEqual(store.one("SELECT state FROM agents WHERE id = 'W'")["state"], "終了")

    def test_subagent_stop(self):
        self.assertEqual(event("SubagentStop", "W")["decision"], "block")
        self.assertEqual(event("SubagentStop", "E")["decision"], "block")
        store.insert("agents", id="J", session=sigma.SESSION, role="ジャッジ", name="ジャッジ-1", state="作業中",
                     job_id=self.x.rho, started=time.time())
        store.update("rebuttals", self.x.rho, state="launched")
        self.assertEqual(event("SubagentStop", "J")["decision"], "block")
        self.assertEqual(event("SubagentStop", "nobody"), {})


if __name__ == "__main__":
    unittest.main()
