import base64
import unittest

from oilgas_custom.asset_barcode import asset_barcode_image, check_digit, get_error


class TestAssetBarcode(unittest.TestCase):
	def test_check_digit(self):
		self.assertEqual(check_digit("400638133393"), "1")
		self.assertEqual(check_digit("7351353"), "7")
		self.assertEqual(check_digit("03600029145"), "2")

	def test_valid(self):
		for code, kind in (
			("ACC-ASS-2026-00001", "CODE-128"),
			("RIG 7-PUMP-02", "CODE-39"),
			("4006381333931", "EAN-13"),
			("73513537", "EAN-8"),
			("036000291452", "UPC-A"),
		):
			self.assertIsNone(get_error(code, kind), (code, kind))
			svg = base64.b64decode(asset_barcode_image(code, kind).split(",", 1)[1])
			self.assertIn(b"<rect", svg)
