import unittest

from demo import load_fixture


class DemoTest(unittest.TestCase):
    def test_fixture(self):
        self.assertEqual(load_fixture()["count"], 2)


if __name__ == "__main__":
    unittest.main()
