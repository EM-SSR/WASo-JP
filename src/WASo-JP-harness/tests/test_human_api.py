"""合格基準の条件 3：形 B（docs/society/design-tests.md「条件 3」）。"""
import unittest

import sigma

from society import HOST, store

HUMAN_POSTS = ("/api/decide", "/api/review/1", "/api/grant", "/api/instruction", "/api/task", "/api/task/1",
               "/api/context/1", "/api/context/1/preview", "/api/agent/W/stop", "/api/agent/W/ask",
               "/api/context/1/revert", "/api/trial", "/api/trial/1/task", "/api/trial/1/timing", "/api/trial/1/answer",
               "/api/waiso-auth/rules/approve")


class HumanApiTest(unittest.TestCase):
    def setUp(self):
        self.x = sigma.fresh()
        self.client, self.stop_server, self.tau = sigma.serve()

    def tearDown(self):
        self.stop_server()

    def refused(self, failed):
        return store.one("SELECT data FROM events WHERE kind = 'human_api_refused' ORDER BY id DESC")["data"]["failed"] == failed

    def test_cookie_and_origin(self):
        grant = {"grant": True}
        self.assertEqual(self.client.request("POST", "/api/grant", grant)[0], 403)
        self.assertTrue(self.refused("cookie"))
        self.client.pair(self.tau)
        port = self.client.base.rsplit(":", 1)[1]
        self.assertEqual(self.client.request("POST", "/api/grant", grant, origin=f"http://localhost:{port}")[0], 403)
        self.assertTrue(self.refused("origin"))
        self.assertEqual(self.client.request("POST", "/api/grant", grant, origin=False)[0], 403)
        self.assertEqual(self.client.request("POST", "/api/grant", grant)[0], 200)

    def test_every_human_post_needs_the_key(self):
        for path in HUMAN_POSTS:
            with self.subTest(path=path):
                self.assertEqual(self.client.request("POST", path, {})[0], 403)

    def test_reads_do_not_need_the_key(self):
        self.assertEqual(self.client.request("GET", "/api/state")[0], 200)

    def test_pair_once(self):
        status, headers = self.client.pair(self.tau)
        self.assertEqual(status, 200)
        for attr in ("HttpOnly", "SameSite=Strict", "Path=/"):
            self.assertIn(attr, headers["Set-Cookie"])
        self.assertEqual(self.client.pair(self.tau)[0], 403)
        self.assertTrue(store.one("SELECT id FROM events WHERE kind = 'pair_refused'"))
        self.assertEqual(self.client.pair("0" * 64)[0], 403)
        self.assertTrue(self.client.base.startswith(f"http://{HOST}:"))


if __name__ == "__main__":
    unittest.main()
