"""hooks/ の中継のスクリプト（フックのイベントの中継、ユーザー設定のフック、サーバーの起動）の試験。"""
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

HOOKS = Path(__file__).resolve().parents[1] / "hooks"
sys.path.insert(0, str(HOOKS))

import ensure
import hook
import user

from society import launch


def stdin(payload):
    return SimpleNamespace(buffer=io.BytesIO(json.dumps(payload).encode("utf-8")))


class HookTest(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        self.harness = mock.patch.object(hook, "HARNESS", self.root / "src" / "harness")
        self.harness.start()

    def tearDown(self):
        self.harness.stop()

    def run_main(self, payload, **patches):
        out = SimpleNamespace(buffer=io.BytesIO())
        err = SimpleNamespace(buffer=io.BytesIO())
        with mock.patch.object(sys, "stdin", stdin(payload)), mock.patch.object(sys, "stdout", out), \
                mock.patch.object(sys, "stderr", err), mock.patch.multiple(launch, **patches):
            hook.main()
        return out.buffer.getvalue().decode("utf-8")

    def test_route_reads_the_port_file(self):
        self.assertNotEqual(hook.route("none").get("WASO_PORT"), "9")
        ports = self.root / ".work" / "ports"
        ports.mkdir(parents=True)
        (ports / "s1").write_text("9\n", encoding="utf-8")
        env = hook.route("s1")
        self.assertEqual(env["WASO_PORT"], "9")
        self.assertTrue(env["WASO_STATE_DIR"].endswith("society-9"))

    def test_output_is_written(self):
        out = self.run_main({"session_id": "s"}, alive=mock.Mock(return_value=True),
                            post=mock.Mock(return_value=(200, b'{"decision": "block"}')))
        self.assertEqual(json.loads(out), {"decision": "block"})
        self.assertEqual(self.run_main({}, alive=mock.Mock(return_value=True),
                                       post=mock.Mock(return_value=(200, b"{}"))), "")

    def test_server_is_started_for_a_registered_session(self):
        ensure_server = mock.Mock()
        self.run_main({"session_id": "s"}, alive=mock.Mock(return_value=False), registered=mock.Mock(return_value=True),
                      ensure_server=ensure_server, post=mock.Mock(return_value=(200, b"{}")))
        ensure_server.assert_called_once()

    def test_unreachable_server(self):
        failing = {"alive": mock.Mock(return_value=True), "post": mock.Mock(side_effect=OSError("拒否"))}
        with self.assertRaises(SystemExit) as stop:
            self.run_main({"session_id": "s"}, registered=mock.Mock(return_value=True), **failing)
        self.assertEqual(stop.exception.code, 2)
        self.assertEqual(self.run_main({"session_id": "s"}, registered=mock.Mock(return_value=False), **failing), "")


class UserTest(unittest.TestCase):
    def test_project_sessions_are_left_to_the_project_hook(self):
        with mock.patch.dict("os.environ", {"CLAUDE_PROJECT_DIR": str(user.REPO)}), \
                mock.patch.object(hook, "main") as main:
            user.main()
        main.assert_not_called()

    def test_other_sessions_go_to_the_relay(self):
        with mock.patch.dict("os.environ", {"CLAUDE_PROJECT_DIR": tempfile.mkdtemp()}), \
                mock.patch.object(hook, "main") as main:
            user.main()
        main.assert_called_once()


class EnsureTest(unittest.TestCase):
    def test_exit_code(self):
        for alive, code in ((True, 0), (False, 1)):
            with mock.patch.object(sys, "argv", ["ensure", "1", tempfile.mkdtemp()]), \
                    mock.patch.object(launch, "ensure_server", return_value=alive) as ensure_server, \
                    self.assertRaises(SystemExit) as stop:
                ensure.main()
            self.assertEqual(stop.exception.code, code)
            self.assertEqual(ensure_server.call_args.kwargs["env"]["WASO_PORT"], "1")


if __name__ == "__main__":
    unittest.main()
