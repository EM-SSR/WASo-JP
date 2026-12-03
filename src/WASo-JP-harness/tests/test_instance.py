"""society/instance.py の試験：状態のディレクトリーとポートを、環境変数を書き換えずに決めること。"""
import json
import socket
import tempfile
import unittest
from unittest import mock

from society import instance, launch


class InstanceTest(unittest.TestCase):
    def test_env_is_read_each_call(self):
        tmp = tempfile.mkdtemp()
        env = {"WASO_STATE_DIR": tmp}
        self.assertEqual(str(instance.state_dir(env)), tmp)
        self.assertEqual(instance.port(env), instance.DEFAULT_PORT)
        (instance.state_dir(env) / "port").write_text("8790", encoding="utf-8")
        self.assertEqual(instance.port(env), 8790)
        self.assertEqual(instance.port(dict(env, WASO_PORT="8800")), 8800)

    def test_busy_default_port_moves_to_free_port(self):
        env = {"WASO_STATE_DIR": tempfile.mkdtemp()}
        with socket.socket() as busy:
            busy.bind((instance.HOST, 0))
            busy.listen()
            taken = busy.getsockname()[1]
            with mock.patch.object(instance, "DEFAULT_PORT", taken):
                chosen = instance.choose_port(env)
        self.assertNotEqual(chosen, taken)
        self.assertEqual(instance.port(env), chosen)

    def test_other_repository_server_is_not_alive(self):
        env = {"WASO_STATE_DIR": tempfile.mkdtemp()}
        other = {"repo": "D:/other", "state_dir": "D:/other/.work/society"}
        with mock.patch("urllib.request.urlopen") as urlopen:
            response = urlopen.return_value.__enter__.return_value
            response.read.return_value = json.dumps(other).encode()
            self.assertFalse(launch.alive(env))
            response.read.return_value = json.dumps(instance.identity(env)).encode()
            self.assertTrue(launch.alive(env))

    def test_identity_names_repository_and_state(self):
        env = {"WASO_STATE_DIR": tempfile.mkdtemp()}
        self.assertEqual(set(instance.identity(env)), {"repo", "state_dir"})


if __name__ == "__main__":
    unittest.main()
