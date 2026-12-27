"""Singleton theo từng lớp, khóa cả bước tạo và khởi tạo khi có nhiều luồng."""

from concurrent.futures import ThreadPoolExecutor
from threading import Barrier, RLock
import unittest


class SingletonMeta(type):
    _instances = {}
    _lock = RLock()

    def __call__(cls, *args, **kwargs):
        with SingletonMeta._lock:
            if cls not in SingletonMeta._instances:
                instance = super().__call__(*args, **kwargs)
                SingletonMeta._instances[cls] = instance
            return SingletonMeta._instances[cls]


class ThreadSafeSettings(metaclass=SingletonMeta):
    initializations = 0

    def __init__(self):
        type(self).initializations += 1
        self.mode = "study"


class TestAdvanced(unittest.TestCase):
    def setUp(self):
        SingletonMeta._instances.clear()
        ThreadSafeSettings.initializations = 0

    def tearDown(self):
        SingletonMeta._instances.clear()
        ThreadSafeSettings.initializations = 0

    def test_concurrent_first_construction(self):
        gate = Barrier(8)

        def construct(_):
            gate.wait(timeout=5)
            return ThreadSafeSettings()

        with ThreadPoolExecutor(max_workers=8) as pool:
            instances = list(pool.map(construct, range(8)))
        self.assertTrue(all(item is instances[0] for item in instances))
        self.assertEqual(ThreadSafeSettings.initializations, 1)

    def test_state_is_not_reinitialized(self):
        first = ThreadSafeSettings()
        first.mode = "practice"
        self.assertEqual(ThreadSafeSettings().mode, "practice")
        self.assertEqual(ThreadSafeSettings.initializations, 1)

    def test_each_class_has_its_own_instance(self):
        class OtherSettings(metaclass=SingletonMeta):
            pass

        self.assertIs(OtherSettings(), OtherSettings())
        self.assertIsNot(ThreadSafeSettings(), OtherSettings())

    def test_failed_initialization_can_retry(self):
        class FlakySettings(metaclass=SingletonMeta):
            attempts = 0

            def __init__(self):
                type(self).attempts += 1
                if type(self).attempts == 1:
                    raise ValueError("First initialization failed")

        with self.assertRaises(ValueError):
            FlakySettings()
        self.assertNotIn(FlakySettings, SingletonMeta._instances)
        instance = FlakySettings()
        self.assertIs(instance, FlakySettings())
        self.assertEqual(FlakySettings.attempts, 2)


if __name__ == "__main__":
    unittest.main()
