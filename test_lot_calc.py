import unittest
from lot_calc import lot_size


class LotSizeTests(unittest.TestCase):
    def test_gold_example(self):
        # 10 000 account, 1 % risk = 100; stop 5.0 away; 100 oz/lot -> 0.20 lot
        lots, risk, dist, loss = lot_size(10000, 1, 2400.0, 2395.0)
        self.assertEqual(lots, 0.20)
        self.assertEqual(risk, 100.0)
        self.assertEqual(loss, 100.0)

    def test_rounds_down_never_up(self):
        lots, *_ = lot_size(1000, 1, 2400.0, 2397.0)  # raw 0.0333 -> 0.03
        self.assertEqual(lots, 0.03)

    def test_max_lot_cap(self):
        lots, *_ = lot_size(100000, 5, 2400.0, 2399.0, max_lot=1.0)
        self.assertEqual(lots, 1.0)

    def test_short_side_same_as_long(self):
        self.assertEqual(lot_size(5000, 2, 2400.0, 2405.0)[0],
                         lot_size(5000, 2, 2400.0, 2395.0)[0])

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            lot_size(1000, 1, 2400.0, 2400.0)
        with self.assertRaises(ValueError):
            lot_size(0, 1, 2400.0, 2395.0)


if __name__ == "__main__":
    unittest.main()
