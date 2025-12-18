import unittest
from diskon_service import DiskonCalculator

class TestDiskonCalculator(unittest.TestCase):

    def setUp(self):
        self.calc = DiskonCalculator()

    def test_diskon_10_persen(self):
        hasil = self.calc.hitung_diskon(1000, 10)
        self.assertEqual(hasil, 990.0)  # SUDAH + PPN

    def test_diskon_nol(self):
        hasil = self.calc.hitung_diskon(500, 0)
        self.assertEqual(hasil, 550.0)  # SUDAH + PPN


if __name__ == "__main__":
    unittest.main()
