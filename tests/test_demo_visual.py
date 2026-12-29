"""Exercise the local demo's HTTP parser in memory without opening a port."""
from io import BytesIO
import json
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

from scripts import demo_visual as demo
from scripts.demo_raciones import ejecutar


class DemoVisualTests(unittest.TestCase):
    def setUp(self):
        self.run_demo = self.enterContext(patch.object(demo.demo_raciones, "ejecutar"))

    def request(self, path, method="POST", host="127.0.0.1:8000", origin="http://127.0.0.1:8000",
                signal="1", extra=""):
        headers = f"Host: {host}\r\n" + extra
        if origin:
            headers += f"Origin: {origin}\r\n"
        if signal:
            headers += f"X-Sabor-Demo: {signal}\r\n"
        sock = Mock()
        sock.makefile.return_value = BytesIO(f"{method} {path} HTTP/1.1\r\n{headers}\r\n".encode())
        demo.Demo(sock, ("127.0.0.1", 1), SimpleNamespace(server_port=8000))
        data = b"".join(call.args[0] for call in sock.sendall.call_args_list)
        head, body = data.split(b"\r\n\r\n")
        self.assertIn(b"X-Frame-Options: DENY", head)
        self.assertNotIn(b"Access-Control-Allow-Origin", head)
        return int(head.split()[1]), body

    def test_only_known_assets_are_read(self):
        with patch.object(demo.Path, "read_bytes", autospec=True, return_value=b"asset") as read:
            for path in ("/", "/logo.png", "/pan.svg", "/cazuela.svg"):
                self.assertEqual(self.request(path, "GET", origin=None, signal=None), (200, b"asset"))
            for path in ("/../README.md", "/docs/", "/probar/3"):
                self.assertEqual(self.request(path, "GET")[0], 404)
            self.assertEqual(read.call_count, 4)
        self.run_demo.assert_not_called()

    def test_rejects_bad_routes_origins_and_bodies_before_mcp(self):
        for path in ("/", "/probar/0", "/probar/41", "/probar/03", "/probar/1?x", "/probar/1.5"):
            self.assertEqual(self.request(path)[0], 404)
        for args in ({"host": "other.invalid"}, {"origin": "http://other.invalid"}, {"origin": None},
                     {"signal": None}, {"signal": "0"}, {"extra": "Host: other.invalid\r\n"}):
            self.assertEqual(self.request("/probar/3", **args)[0], 403)
        for header in ("Content-Length: 1", "Transfer-Encoding: chunked"):
            self.assertEqual(self.request("/probar/3", extra=header + "\r\n")[0], 400)
        self.run_demo.assert_not_called()

    def test_valid_counts_reach_the_demo(self):
        for n in (1, 10, 39, 40):
            self.run_demo.return_value = {"personas": n}
            status, body = self.request(f"/probar/{n}", extra="Content-Length: 0\r\n")
            self.run_demo.assert_awaited_with(n)
            self.assertEqual((status, json.loads(body)), (200, self.run_demo.return_value))

    def test_three_people_over_http_with_real_mcp_and_temporary_sqlite(self):
        self.run_demo.side_effect = ejecutar
        status, body = self.request("/probar/3")
        self.assertEqual(status, 200)
        report = json.loads(body)
        self.assertEqual(report["personas"], 3)
        self.assertEqual(report["rechazo"], "invalid_argument")
        self.assertEqual(report["lineas_tras_rechazo"], 0)
        self.assertEqual(report["factores"], {"pan-con-tomate": 1.5, "gazpacho": 0.75})
        self.assertCountEqual(report["lista"], ["180 g pan", "900 g tomate", "90 g pepino",
                                               "45 ml aceite de oliva"])

    def test_failure_does_not_expose_details(self):
        self.run_demo.side_effect = RuntimeError("private path")
        status, body = self.request("/probar/3")
        self.assertEqual(status, 500)
        self.assertNotIn(b"private", body)
