import os
import sys
import unittest

os.environ.setdefault("REDIS_HOST", "127.0.0.1")
os.environ.setdefault("REDIS_PORT", "6379")

sys.path.insert(0, os.path.dirname(__file__))
import main
from tornado.testing import AsyncHTTPTestCase

AsyncHTTPTestCase.__test__ = False


class TestHospitalApp(AsyncHTTPTestCase):
    __test__ = True

    def runTest(self):
        pass

    def setUp(self):
        super().setUp()
        main.init_db()

    def get_app(self):
        return main.make_app()

    def test_main_page(self):
        response = self.fetch("/")
        self.assertEqual(response.code, 200)

    def test_hospital_get(self):
        response = self.fetch("/hospital")
        self.assertEqual(response.code, 200)

    def test_hospital_post_and_get(self):
        response = self.fetch(
            "/hospital",
            method="POST",
            body="name=TestHosp&address=TestAddr&beds_number=10&phone=12345",
            headers={"Content-Type": "application/x-www-form-urlencoded"},
        )
        self.assertEqual(response.code, 200)
        self.assertIn(b"OK: ID", response.body)


if __name__ == "__main__":
    unittest.main()