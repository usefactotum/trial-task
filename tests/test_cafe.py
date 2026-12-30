import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cafe import bill  # noqa: E402


class Bill(unittest.TestCase):
    def test_simple_order(self):
        self.assertEqual(bill({"coffee": 1, "tea": 1}), 5.30)

    def test_regular_guest_pays_to_the_cent(self):
        self.assertEqual(bill({"coffee": 3}, regular=True), 7.83)

    def test_delivery_is_paid_below_20(self):
        self.assertEqual(bill({"sandwich": 1}, delivery=True), 9.70)

    def test_delivery_is_free_from_exactly_20(self):
        self.assertEqual(bill({"tea": 2, "cake": 2, "sandwich": 1}, delivery=True), 20.00)


if __name__ == "__main__":
    unittest.main()
