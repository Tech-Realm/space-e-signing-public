#!/usr/bin/env python3
"""Add an empty signature form field (/FT /Sig widget) to a PDF page, so a signing tool (Adobe, pyHanko,
Documenso, DocuSeal) knows where to sign.

usage: add_sig_field.py in.pdf out.pdf --name Signer1 --page 1 --rect 72,100,272,150
rect = x1,y1,x2,y2 in PDF points from the bottom-left (A4 = 595 x 842).
"""
import sys
from pypdf import PdfReader, PdfWriter
from pypdf.generic import (ArrayObject, DictionaryObject, FloatObject, NameObject, NumberObject, TextStringObject)


def main(a):
    if len(a) < 2:
        print(__doc__)
        return 2
    name = a[a.index("--name") + 1] if "--name" in a else "Signature1"
    pno = int(a[a.index("--page") + 1]) if "--page" in a else 1
    rect = [float(x) for x in (a[a.index("--rect") + 1] if "--rect" in a else "72,100,272,150").split(",")]
    r = PdfReader(a[0])
    w = PdfWriter()
    w.append(r)
    page = w.pages[pno - 1]
    field = DictionaryObject({
        NameObject("/Type"): NameObject("/Annot"), NameObject("/Subtype"): NameObject("/Widget"),
        NameObject("/FT"): NameObject("/Sig"), NameObject("/T"): TextStringObject(name),
        NameObject("/Rect"): ArrayObject([FloatObject(x) for x in rect]), NameObject("/F"): NumberObject(4),
        NameObject("/P"): page.indirect_reference,
    })
    ref = w._add_object(field)
    annots = page.get("/Annots") or ArrayObject()
    annots.append(ref)
    page[NameObject("/Annots")] = annots
    root = w._root_object
    acro = root.get("/AcroForm")
    if acro is None:
        acro = DictionaryObject({NameObject("/Fields"): ArrayObject()})
        root[NameObject("/AcroForm")] = w._add_object(acro)
    acro = acro.get_object()
    acro[NameObject("/Fields")].append(ref)
    acro[NameObject("/SigFlags")] = NumberObject(3)
    with open(a[1], "wb") as f:
        w.write(f)
    print("added /Sig field %r on page %d" % (name, pno))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
