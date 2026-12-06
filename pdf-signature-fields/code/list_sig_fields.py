#!/usr/bin/env python3
"""List signature fields in a PDF and whether each is signed (/V present). Exit 0 always; prints JSON."""
import json
import sys
from pypdf import PdfReader

r = PdfReader(sys.argv[1])
out = []
for f in (r.get_fields() or {}).values():
    if f.get("/FT") == "/Sig":
        v = f.get("/V")
        out.append({"name": f.get("/T"), "signed": v is not None,
                    "filter": str(v.get_object().get("/Filter")) if v is not None else None,
                    "subfilter": str(v.get_object().get("/SubFilter")) if v is not None else None})
print(json.dumps({"signature_fields": out}))
