"""合格基準の条件 2：形 A と集合 Ξ（docs/society/design-tests.md「条件 2」）。"""
import unittest
from unittest import mock

import sigma

from society import HARNESS, guard, hooks, instance, operations, store


def calls(lam):
    """λ を入れた 4 種類の呼出し：Bash、PowerShell、WebFetch、実行できる拡張子のファイルへの Write。"""
    return [("Bash", {"command": f"echo {lam}"}), ("PowerShell", {"command": f"Write-Output {lam}"}),
            ("WebFetch", {"url": f"http://{lam}/", "prompt": "x"}),
            ("Write", {"file_path": "D:/tmp/x.py", "content": f"# {lam}"})]


class GuardTest(unittest.TestCase):
    def setUp(self):
        self.x = sigma.fresh()

    def deny(self, agent, tool, ti):
        return guard.guard_pre(sigma.SESSION, agent, tool, ti)

    def test_every_lambda_is_denied_for_everyone(self):
        for lam in guard.lambdas():
            for tool, ti in calls(lam):
                for agent in ("o", "W"):
                    with self.subTest(lam=lam, tool=tool, agent=agent):
                        self.assertIsNotNone(self.deny(agent, tool, ti))
        self.assertTrue(store.one("SELECT id FROM events WHERE kind = 'guard_deny'"))

    def test_case_and_backslash(self):
        self.assertIsNotNone(self.deny("o", "Bash", {"command": r"type .WORK\SOCIETY\state.db"}))

    def test_ui_tools_and_page_scripts(self):
        for tool in ("mcp__claude-in-chrome__navigate", "mcp__computer-use__screenshot", guard.PANE_JS):
            for agent in ("o", "W"):
                self.assertIsNotNone(self.deny(agent, tool, {}))

    def test_ensure_command(self):
        cmd = {"command": guard.ensure_command()}
        reason = self.deny("o", "Bash", cmd)
        self.assertIsNotNone(reason)
        self.assertNotIn(guard.ensure_command(), reason)
        operations.stop(sigma.SESSION, "W")
        self.assertIsNone(self.deny("o", "Bash", cmd))
        self.assertIn(guard.ensure_command(), self.deny("o", "Bash", {"command": f"curl 127.0.0.1:{instance.port()}"}))

    def test_browser_pane(self):
        ti = {"url": f"http://127.0.0.1:{instance.port()}/"}
        self.assertIsNone(self.deny("o", "mcp__Claude_Browser__navigate", ti))
        self.assertIsNotNone(self.deny("W", "mcp__Claude_Browser__navigate", ti))

    def test_inputs_that_do_not_run(self):
        self.assertIsNone(self.deny("o", "Read", {"file_path": ".work/society/state.db"}))
        self.assertIsNone(self.deny("o", "Write", {"file_path": "D:/tmp/x.md", "content": ".work/society"}))

    def test_harness_sources(self):
        path = f"{HARNESS.as_posix()}/society/x.py"
        for tool, ti in (("Write", {"file_path": path, "content": "from society import store"}),
                         ("Edit", {"file_path": path, "old_string": "a", "new_string": "import society"}),
                         ("Write", {"file_path": path.upper().replace("/", "\\"), "content": "from society import x"}),
                         ("NotebookEdit", {"notebook_path": f"{HARNESS.as_posix()}/x.ipynb", "new_source": "import society"})):
            self.assertIsNone(self.deny("o", tool, ti), tool)
            if tool in ("Write", "Edit"):
                self.assertIsNotNone(self.deny("W", tool, ti), tool)
        escape = f"{HARNESS.as_posix()}/../../.work/society/state.py"
        self.assertIsNotNone(self.deny("o", "Write", {"file_path": escape, "content": "from society import x"}))
        self.assertIsNotNone(self.deny("o", "Write", {"file_path": "D:/tmp/y.py", "content": "from society import x"}))

    def test_state_directory_inside_harness(self):
        inside = HARNESS / "tmp_state"
        with mock.patch.object(instance, "state_dir", lambda env=None: inside):
            ti = {"file_path": f"{inside.as_posix()}/state.py", "content": "from society import x"}
            self.assertIsNotNone(self.deny("o", "Write", ti))

    def test_stopped_agent(self):
        operations.stop(sigma.SESSION, "W", note="試験の停止")
        for tool, ti in (("Edit", {"file_path": "a.md"}), ("Bash", {"command": "ls"}), ("mcp__waso__waso_send", {})):
            self.assertIn("試験の停止", self.deny("W", tool, ti))
        for name in ("waso_inbox", "waso_status", "waso_state", "waso_verdict", "waso_judgment"):
            self.assertIsNone(self.deny("W", f"mcp__waso__{name}", {}))

    def test_through_hooks(self):
        out = hooks.handle({"session_id": sigma.SESSION, "hook_event_name": "PreToolUse", "agent_id": "W",
                            "tool_name": "Bash", "tool_input": {"command": "sqlite3 .work/society/state.db"}})
        self.assertEqual(out["hookSpecificOutput"]["permissionDecision"], "deny")


if __name__ == "__main__":
    unittest.main()
