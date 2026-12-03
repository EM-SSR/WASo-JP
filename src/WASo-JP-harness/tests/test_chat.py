"""society.chat の試験。src/WASo-JP-harness で python -m unittest tests.test_chat を走らせる。"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from society import chat, store


def checks(found):
    return [f["check"] for f in found]


def entry(text, sidechain=False, timestamp="2026-11-28T00:00:00.000Z"):
    return json.dumps({"type": "assistant", "isSidechain": sidechain, "timestamp": timestamp,
                       "message": {"content": [{"type": "text", "text": text}, {"type": "tool_use"}]}},
                      ensure_ascii=False) + "\n"


class DemonstrativeTest(unittest.TestCase):
    def test_two_demonstratives_in_a_sentence(self):
        found = chat.demonstratives("その規則は、この表にございます。規則の表を確認いたします。")
        self.assertEqual([f["quote"] for f in found], ["その規則は、この表にございます。"])


class LatinTest(unittest.TestCase):
    def test_english_word_is_finding(self):
        self.assertEqual([f["quote"] for f in chat.latin("サーバーの process を止めます。")], ["process"])

    def test_names_codes_ids_and_units_pass(self):
        text = "ISO と Windows の `launch.py` を、S1000D と ECSS-E-ST-40C で 614 KB の [表](docs/a.md) に書きます。"
        self.assertEqual(chat.latin(text), [])


class KeigoTest(unittest.TestCase):
    def test_plain_ending(self):
        self.assertEqual(checks(chat.keigo("サーバーを止めた。")), ["keigo-level"])

    def test_teineigo_only(self):
        self.assertIn("丁寧語だけ", chat.keigo("ウィンドウは 0 個でした。")[0]["message"])

    def test_keigo_passes(self):
        text = "サーバーを起動し直しいたしました。その結果、ウィンドウは 0 個でございました。管理画面でご確認ください。"
        self.assertEqual(chat.keigo(text), [])

    def test_trailing_parenthesis_is_ignored(self):
        self.assertEqual(chat.keigo("承認をいただきました（決定 67）。"), [])

    def test_to_ori_is_not_keigo(self):
        self.assertEqual(checks(chat.keigo("次のとおりです。")), ["keigo-level"])

    def test_lines_without_kana_are_skipped(self):
        self.assertEqual(chat.keigo("| 2026-11-28 | 0 |\n"), [])


class ChatTextlintTest(unittest.TestCase):
    """textlint のチャットの設定（prh-chat.yml）を実際に走らせる。npx と npm のキャッシュが要る。"""

    def prh(self, text):
        from society import strong
        return [f for f in strong.lint(text, chat=True) if f["check"] == "prh"]

    def test_jargon_and_double_keigo_are_findings(self):
        found = self.prh("ファイルを検査いたしました。所見と問い合わせを拝見させていただきました。")
        self.assertEqual(len(found), 4)

    def test_noun_form_of_kensa_is_test(self):
        # 2026-11-29 のユーザーの指示で、名詞の「検査」も、チャットでは「テスト」と書く
        self.assertEqual(len(self.prh("ハーネスの検査の結果でございます。")), 1)

    def test_dash_and_underscore(self):
        self.assertEqual(len(self.prh("値は — でございます。")), 1)
        self.assertEqual(self.prh("`stmt_star` の値でございます。"), [])


class WatchTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        store.connect(self.tmp / "state.db")
        self.log = self.tmp / "t.jsonl"
        self.log.write_text("", encoding="utf-8")
        self.p = {"transcript_path": str(self.log)}
        lint = mock.patch("society.strong.lint", return_value=[])
        lint.start()
        self.addCleanup(lint.stop)

    def add(self, text, sidechain=False):
        with self.log.open("a", encoding="utf-8") as f:
            f.write(entry(text, sidechain))

    def test_history_before_first_read_is_skipped(self):
        self.add("サーバーを止めた。")
        self.assertIsNone(chat.watch("s", self.p))

    def test_violation_stays_until_rewritten(self):
        chat.watch("s", self.p)
        self.add("サーバーを止めた。")
        self.assertTrue(chat.watch("s", self.p))
        self.assertTrue(chat.watch("s", self.p), "書き直しのない次の呼出しも止める")
        self.add("サーバーを止めさせていただきました。その結果を申し上げます。")
        self.assertIsNone(chat.watch("s", self.p))

    def test_subagent_text_is_not_checked(self):
        chat.watch("s", self.p)
        self.add("サーバーを止めた。", sidechain=True)
        self.assertIsNone(chat.watch("s", self.p))

    def test_last_message_and_question_are_checked(self):
        chat.watch("s", self.p)
        self.assertTrue(chat.watch("s", dict(self.p, last_assistant_message="終わった。")))
        question = {"questions": [{"question": "どれを選ぶか？", "options": [{"label": "A", "description": ""}]}]}
        self.assertTrue(chat.watch("t", self.p, chat.question_text(question)))


class HookTest(WatchTest):
    def setUp(self):
        super().setUp()
        store.insert("sessions", id="s", goal="", started=0)

    def hook(self, event, **extra):
        from society import hooks
        return hooks.handle({"tool_name": "Read", **self.p, "session_id": "s", "hook_event_name": event, **extra})

    def test_pre_tool_use_is_denied_and_stop_is_blocked(self):
        self.hook("PreToolUse")
        self.add("サーバーを止めた。")
        out = self.hook("PreToolUse")
        self.assertEqual(out["hookSpecificOutput"]["permissionDecision"], "deny")
        self.assertEqual(self.hook("Stop")["decision"], "block")

    def test_subagent_event_is_not_checked(self):
        self.hook("PreToolUse")
        self.add("サーバーを止めた。")
        self.assertNotIn("hookSpecificOutput", self.hook("PreToolUse", agent_id="a1") or {})

    def test_rewrite_clears_violation_and_older_lines(self):
        self.hook("PreToolUse")
        self.add("サーバーを止めた。")
        self.hook("PreToolUse")
        bad = self.hook("PreToolUse", tool_name="mcp__waso__waso_rewrite", tool_input={"text": "止めた。"})
        self.assertEqual(bad["hookSpecificOutput"]["permissionDecision"], "deny")
        good = self.hook("PreToolUse", tool_name="mcp__waso__waso_rewrite",
                         tool_input={"text": "サーバーを止めさせていただきました。"})
        self.assertEqual(good["hookSpecificOutput"]["permissionDecision"], "allow")
        # 受け付けた時刻より前に書かれた行は、遅れて記録に現れても校閲しない。
        self.add("遅れて現れた行だ。")
        self.assertNotIn("hookSpecificOutput", self.hook("PreToolUse"))

    def test_stop_is_blocked_until_granted(self):
        self.hook("PreToolUse")
        self.assertIn("終了を許可", self.hook("Stop")["reason"])
        store.run("UPDATE sessions SET grant_stop = 1 WHERE id = 's'")
        self.assertEqual(self.hook("Stop"), {})

    def test_human_prompt_revokes_grant(self):
        store.run("UPDATE sessions SET grant_stop = 1 WHERE id = 's'")
        self.hook("UserPromptSubmit", prompt="次の作業を進めてください。")
        self.assertEqual(store.one("SELECT grant_stop FROM sessions WHERE id = 's'")["grant_stop"], 0)

    def test_end_notice_ends_subagent(self):
        store.insert("agents", id="a2", session="s", role="ライター", name="ライター-2", state="作業中")
        self.hook("UserPromptSubmit", prompt="<task-notification>\n<task-id>a2</task-id>\n<status>completed</status>")
        self.assertEqual(store.one("SELECT state FROM agents WHERE id = 'a2'")["state"], "終了")

    def test_wait_returns_when_subagent_ends(self):
        from society import tools
        store.insert("agents", id="a1", session="s", role="ライター", name="ライター-1", state="終了")
        self.assertIn("作業中のサブエージェントはない", tools.t_wait("s", "o", seconds=1))


if __name__ == "__main__":
    unittest.main()
