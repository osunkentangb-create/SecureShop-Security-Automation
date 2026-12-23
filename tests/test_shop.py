import json
import os
import unittest
from urllib.error import HTTPError
from urllib.request import Request, urlopen

BASE = "http://127.0.0.1:8005"

class ShopTests(unittest.TestCase):
    def test_public_products(self):
        with urlopen(BASE + "/api/products", timeout=5) as response:
            self.assertEqual(response.status, 200)
            self.assertIsInstance(json.load(response), list)
            self.assertEqual(response.headers.get("X-Content-Type-Options"), "nosniff")

    def test_admin_requires_authorization(self):
        for headers in ({}, {"Authorization": "Bearer INVALID-LAB-TOKEN"}):
            request = Request(BASE + "/api/admin", headers=headers)
            with self.subTest(headers_present=bool(headers)):
                with self.assertRaises(HTTPError) as failure:
                    with urlopen(request, timeout=5):
                        pass
                with failure.exception as response:
                    self.assertIn(response.code, (401, 403))

    def test_authorized_admin(self):
        token = os.getenv("SECURESHOP_ADMIN_TOKEN")
        if not token:
            self.fail("Set the disposable SECURESHOP_ADMIN_TOKEN in the test shell.")
        request = Request(BASE + "/api/admin", headers={"Authorization": "Bearer " + token})
        with urlopen(request, timeout=5) as response:
            self.assertEqual(response.status, 200)
            self.assertIn("total_customers", json.load(response))

if __name__ == "__main__":
    unittest.main(verbosity=2)
