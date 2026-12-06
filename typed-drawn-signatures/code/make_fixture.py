#!/usr/bin/env python3
"""Make a 1-page A4 test PDF with text (no Chrome needed): make_fixture.py out.pdf "Agreement text" """
import sys
from pypdf import PdfWriter
from pypdf.generic import DecodedStreamObject, DictionaryObject, NameObject

out, text = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else "Test agreement")
w = PdfWriter()
page = w.add_blank_page(595, 842)
font = DictionaryObject({NameObject("/Type"): NameObject("/Font"), NameObject("/Subtype"): NameObject("/Type1"),
                         NameObject("/BaseFont"): NameObject("/Helvetica")})
page[NameObject("/Resources")] = DictionaryObject({NameObject("/Font"): DictionaryObject({NameObject("/F1"): w._add_object(font)})})
safe = text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
s = DecodedStreamObject()
s.set_data(("BT /F1 14 Tf 72 760 Td (%s) Tj ET\nBT /F1 10 Tf 72 140 Td (Signature:) Tj ET" % safe).encode("latin-1"))
page[NameObject("/Contents")] = w._add_object(s)
with open(out, "wb") as f:
    w.write(f)
print("fixture:", out)
