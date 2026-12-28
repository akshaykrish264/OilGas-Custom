"""Barcodes on Asset: checks on save, and the barcode image for printing."""

import base64
import re

import frappe
from frappe import _

# Digits in the full code, including the check digit
DIGITS = {"EAN-13": 13, "EAN-8": 8, "UPC-A": 12}
# $ / + % are left out: many scanners read them as shift codes, so "/P" scans as "0"
CODE39 = re.compile(r"[0-9A-Z \-.]+")
CODE128 = re.compile(r"[\x20-\x7e]+")


def clear_on_split(doc, method=None):
	"""ERPNext copies every field when an asset is split. The labels stay on the original."""
	if doc.get("split_from"):
		doc.set("asset_barcodes", [])


def validate_barcodes(doc, method=None):
	seen = {}
	for row in doc.get("asset_barcodes") or []:
		row.barcode_type = row.barcode_type or "CODE-128"
		row.barcode = (row.barcode or "").strip()
		if row.barcode_type == "CODE-39":
			row.barcode = row.barcode.upper()

		if error := get_error(row.barcode, row.barcode_type):
			frappe.throw(_("Barcodes row {0}: {1}").format(row.idx, error))
		if row.barcode in seen:
			frappe.throw(
				_("Barcodes row {0}: {1} is already in row {2}").format(
					row.idx, frappe.bold(frappe.utils.escape_html(row.barcode)), seen[row.barcode]
				)
			)
		seen[row.barcode] = row.idx

	if not seen:
		return

	# A cancelled asset gives its barcodes up, so that its amendment can keep them
	used = frappe.get_all(
		"Asset Barcode",
		filters={
			"parenttype": "Asset",
			"parent": ["!=", doc.name or ""],
			"barcode": ["in", list(seen)],
			"docstatus": ["!=", 2],
		},
		fields=["barcode", "parent"],
		limit=1,
	)
	if used:
		frappe.throw(
			_("Barcode {0} is already used in Asset {1}").format(
				frappe.bold(frappe.utils.escape_html(used[0].barcode)),
				frappe.utils.get_link_to_form("Asset", used[0].parent),
			)
		)


def get_error(barcode, barcode_type):
	"""Return why the barcode cannot be printed as this type, or None."""
	if not barcode:
		return _("enter a barcode")

	if length := DIGITS.get(barcode_type):
		if not re.fullmatch(r"[0-9]+", barcode) or len(barcode) != length:
			return _("{0} needs exactly {1} digits").format(barcode_type, length)
		expected = check_digit(barcode[:-1])
		if barcode[-1] != expected:
			return _("the last digit of this {0} code should be {1}").format(barcode_type, expected)
	elif barcode_type == "CODE-39" and not CODE39.fullmatch(barcode):
		return _("CODE-39 allows only letters, digits, spaces, - and . (use CODE-128 for other symbols)")
	elif barcode_type == "CODE-128" and not CODE128.fullmatch(barcode):
		return _("CODE-128 allows only plain English letters, digits and symbols")


def check_digit(digits):
	"""GS1 check digit: weights 3, 1, 3, ... from the right."""
	total = sum(int(d) * (3 if i % 2 == 0 else 1) for i, d in enumerate(reversed(digits)))
	return str(-total % 10)


def asset_barcode_image(barcode, barcode_type):
	"""Return the barcode as an SVG data URI, for <img src> in print formats."""
	from barcode import EAN8, EAN13, UPCA, Code39, Code128
	from barcode.writer import SVGWriter

	writer = SVGWriter()
	if barcode_type == "CODE-39":
		code = Code39(barcode, writer=writer, add_checksum=False)
	else:
		classes = {"EAN-13": EAN13, "EAN-8": EAN8, "UPC-A": UPCA}
		code = classes.get(barcode_type, Code128)(barcode, writer=writer)

	svg = code.render(
		{
			"module_width": 0.33,
			"module_height": 14,
			"quiet_zone": 4,
			"write_text": False,
		}
	)
	return "data:image/svg+xml;base64," + base64.b64encode(svg).decode()
