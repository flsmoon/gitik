import unittest

import converter


class ConverterTest(unittest.TestCase):
    def test_pearls_to_crowns(self):
        self.assertEqual(converter.to_crowns(3, "PRL"), 36)

    def test_crowns_to_pearls(self):
        self.assertEqual(converter.from_crowns(24, "PRL"), 2)
 
    def test_convert_crowns_to_pearls(self):
        self.assertEqual(converter.convert(6, "CRN", "PRL"), 0.5)
