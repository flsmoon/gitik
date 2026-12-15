import unittest

import converter


class ConverterTest(unittest.TestCase):
    def test_pearls_to_crowns(self):
        self.assertEqual(converter.to_crowns(3, "PRL"), 36)

    def test_crowns_to_pearls(self):
        self.assertEqual(converter.from_crowns(24, "PRL"), 2)
 
    def test_convert_crowns_to_pearls(self):
        self.assertEqual(converter.convert(6, "CRN", "PRL"), 0.5)

    def test_star_dust_to_crowns(self):
        self.assertEqual(converter.to_crowns(8, "STR"), 2)

    def test_pearl_to_star_dust(self):
        self.assertEqual(converter.convert(1, "PRL", "STR"), 48)

    def test_moon_candy_to_crowns(self):
        self.assertEqual(converter.to_crowns(10, "MNL"), 5)

    def test_crowns_to_moon_candy(self):
        self.assertEqual(converter.from_crowns(3, "MNL"), 6)
