"""society/server.py の HTTP の要求と MCP の中継、society/launch.py のサーバーの起動の試験。"""
import json
import os
import tempfile
import unittest
import urllib.request
from pathlib import Path
from unittest import mock

import sigma

from society import launch, server, store


class ServerTest(unittest.TestCase):
    def setUp(self):
        self.x = sigma.fresh()
        self.client, self.stop_server, tau = sigma.serve()
        self.client.pair(tau)

    def tearDown(self):
        self.stop_server()

    def get(self, path):
        return self.client.request("GET", path)[:2]

    def test_json_routes(self):
        for path in ("/api/state", "/api/identity", "/api/stats", "/api/history?obj=task", "/api/harnesses",
                     f"/api/context/{self.x.c}/versions", f"/api/context/{self.x.c}/text",
                     f"/api/context/{self.x.c}/parts"):
            with self.subTest(path=path):
                self.assertEqual(self.get(path)[0], 200)
        self.assertEqual(self.get("/api/context/99999/text")[0], 404)

    def test_static_files(self):
        with urllib.request.urlopen(self.client.base + "/") as res:
            self.assertIn("text/html", res.headers["Content-Type"])
        with urllib.request.urlopen(self.client.base + "/app.js") as res:
            self.assertIn("javascript", res.headers["Content-Type"])
        self.assertEqual(self.get("/no-such-file.txt")[0], 404)
        self.assertEqual(self.get("/harness/nothing/x.js")[0], 404)

    def test_human_posts(self):
        post = lambda path, body: self.client.request("POST", path, body)[:2]
        self.assertEqual(post("/api/instruction", {"text": "指示"})[0], 200)
        self.assertEqual(post("/api/task", {"title": "作業"})[0], 200)
        self.assertEqual(post(f"/api/task/{self.x.t}", {"state": "完了"})[0], 200)
        self.assertEqual(post("/api/decide", {"msg_id": self.x.mp, "decision": "reject"})[0], 200)
        self.assertEqual(post("/api/decide", {"msg_id": self.x.mp, "decision": "approve"})[0], 400)
        self.assertEqual(post(f"/api/review/{self.x.r}", {"decision": "withdraw"})[0], 200)
        self.assertEqual(post(f"/api/review/{self.x.r}", {"decision": "approve"})[0], 400)
        self.assertEqual(post("/api/grant", {"grant": True})[0], 200)
        self.assertEqual(post(f"/api/context/{self.x.c}/preview", {"files": sigma.FILES})[0], 200)
        self.assertEqual(post("/api/no-such-route", {})[0], 404)
        self.assertEqual(post("/api/task/1", {})[0], 404)

    def test_mcp(self):
        def rpc(method, **params):
            return server.mcp({"jsonrpc": "2.0", "id": 1, "method": method, "params": params})

        self.assertEqual(rpc("initialize")["result"]["serverInfo"]["name"], "waso")
        self.assertTrue(rpc("tools/list")["result"]["tools"])
        self.assertTrue(rpc("tools/call", name="waso_state", arguments={})["result"]["isError"])
        ok = rpc("tools/call", name="waso_state", arguments={"_agent": "o", "_session": sigma.SESSION})
        self.assertFalse(ok["result"]["isError"])
        with mock.patch("society.tools.call", side_effect=RuntimeError("壊れた")):
            self.assertIn("RuntimeError", rpc("tools/call", name="waso_state")["result"]["content"][0]["text"])
        self.assertEqual(rpc("ping")["result"], {})
        self.assertIn("error", rpc("nothing"))
        self.assertIsNone(server.mcp({"method": "notifications/initialized"}))

    def test_post_mcp_and_hook(self):
        req = {"jsonrpc": "2.0", "id": 7, "method": "ping"}
        status, body, _ = self.client.request("POST", "/mcp", req, cookie=False, origin=False)
        self.assertEqual((status, body["id"]), (200, 7))
        status, body, _ = self.client.request("POST", "/hook", {"session_id": "other", "hook_event_name": "Stop"},
                                              cookie=False, origin=False)
        self.assertEqual((status, body), (200, {}))

    def test_state_without_session(self):
        store.run("DELETE FROM sessions")
        self.assertIsNone(server.state()["session"])


class LaunchTest(unittest.TestCase):
    def setUp(self):
        self.env = {"WASO_STATE_DIR": tempfile.mkdtemp(), "WASO_PORT": "1"}

    def test_alive_and_ensure_without_server(self):
        self.assertFalse(launch.alive(self.env))
        with mock.patch.object(launch, "spawn") as spawn, mock.patch.object(launch.time, "sleep"):
            self.assertFalse(launch.ensure_server(wait=0.01, env=self.env))
        spawn.assert_called_once()

    def test_lock_is_taken_once(self):
        lock = Path(self.env["WASO_STATE_DIR"]) / "spawn.lock"
        self.assertTrue(launch.take_lock(lock, 30))
        self.assertFalse(launch.take_lock(lock, 30))
        os.utime(lock, (0, 0))
        self.assertTrue(launch.take_lock(lock, 30))

    def test_registered(self):
        self.assertFalse(launch.registered("s", self.env))
        (Path(self.env["WASO_STATE_DIR"]) / "sessions.txt").write_text("s\n", encoding="utf-8")
        self.assertTrue(launch.registered("s", self.env))

    def test_spawn_starts_a_hidden_process(self):
        with mock.patch.object(launch.subprocess, "Popen") as popen:
            launch.spawn(self.env)
        self.assertEqual(popen.call_args.kwargs["env"]["WASO_PORT"], "1")
        self.assertIsInstance(launch.without_console(), bool)

    def test_post(self):
        with mock.patch("urllib.request.urlopen") as urlopen:
            response = urlopen.return_value.__enter__.return_value
            response.status, response.read.return_value = 200, json.dumps({"ok": True}).encode()
            self.assertEqual(launch.post("/hook", {}, env=self.env), (200, b'{"ok": true}'))


if __name__ == "__main__":
    unittest.main()
