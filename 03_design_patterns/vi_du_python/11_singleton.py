"""Singleton cơ bản cho một lớp cụ thể, trong chương trình đơn luồng."""

import unittest


class AppSettings:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if getattr(self, "_initialized", False):
            return
        self.mode = "study"
        self._initialized = True


class TestExample(unittest.TestCase):
    def setUp(self):
        AppSettings._instance = None

    def tearDown(self):
        AppSettings._instance = None

    def test_same_identity(self):
        first = AppSettings()
        second = AppSettings()
        self.assertIs(first, second)

    def test_repeated_construction_preserves_state(self):
        first = AppSettings()
        first.mode = "practice"
        second = AppSettings()
        self.assertEqual(second.mode, "practice")


def demo():
    first = AppSettings()
    first.mode = "practice"
    second = AppSettings()
    print(f"Same instance: {first is second}")
    print(f"Mode seen by second: {second.mode}")


if __name__ == "__main__":
    demo()
