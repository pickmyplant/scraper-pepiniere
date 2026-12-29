"""Connexion refusée (29/12/2026) : arrêt propre, repris plus tard, au lieu d'un plantage ou d'une erreur par plante."""
import os
import sys
import unittest
from unittest import mock

import requests

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import http as H   # noqa: E402


class Refus(unittest.TestCase):
    def setUp(self):
        p = mock.patch.object(H.time, "sleep")
        p.start()
        self.addCleanup(p.stop)

    def test_robots_injoignable(self):
        with mock.patch.object(H.requests.Session, "get", side_effect=requests.ConnectionError):
            with self.assertRaises(H.Bloque) as c:
                H.ClientPoli("https://x.test", 0, 0)
        self.assertTrue(c.exception.temporaire)

    def test_pages_de_suite(self):
        ok = mock.Mock(status_code=200, content=b"", text="")
        with mock.patch.object(H.requests.Session, "get", return_value=ok):
            client = H.ClientPoli("https://x.test", 0, 0)
        with mock.patch.object(H.requests.Session, "get", side_effect=requests.ConnectionError):
            for _ in range(H.config.COUPURES_MAX - 1):
                with self.assertRaises(requests.ConnectionError):
                    client.get("https://x.test/a")
            with self.assertRaises(H.Bloque):
                client.get("https://x.test/a")


if __name__ == "__main__":
    unittest.main()
