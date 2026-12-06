#!/usr/bin/env python3
"""Stamp a typed or drawn signature (+ name, date, document id) onto a PDF page.

usage: stamp_signature.py in.pdf out.pdf --name "Full Name" [--image drawn.png] [--page N] [--x 72 --y 100]
       [--date YYYY-MM-DD] [--doc-id ID]
Builds a transparent overlay page with headless Chrome (script font for typed signatures, or the PNG for a drawn one)
and merges it onto the page with pypdf. This is an *electronic* signature mark (intent + identity + audit trail),
not a cryptographic digital signature; pair it with audit.py, or use pyHanko/Documenso for PAdES.
"""
import base64
import datetime
import html
import os
import shutil
import subprocess
import sys
import tempfile
from pypdf import PdfReader, PdfWriter

CHROMES = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Chromium.app/Contents/MacOS/Chromium",
           "google-chrome", "chromium", "chromium-browser", "msedge"]


def chrome():
    for c in CHROMES:
        p = c if os.path.isabs(c) else shutil.which(c)
        if p and os.path.exists(p):
            return p
    raise SystemExit("needs Chrome/Chromium for the overlay")


def arg(a, k, d=None):
    return a[a.index(k) + 1] if k in a else d


def main(a):
    if len(a) < 2 or "--name" not in a:
        print(__doc__)
        return 2
    src, dst, name = a[0], a[1], arg(a, "--name")
    pno, x, y = int(arg(a, "--page", 1)), float(arg(a, "--x", 72)), float(arg(a, "--y", 100))
    date = arg(a, "--date", datetime.date.today().isoformat())
    doc_id = arg(a, "--doc-id", "")
    r = PdfReader(src)
    pg = r.pages[pno - 1]
    wpt, hpt = float(pg.mediabox.width), float(pg.mediabox.height)
    img = arg(a, "--image")
    mark = ('<img src="data:image/png;base64,%s" style="height:42pt">' % base64.b64encode(open(img, "rb").read()).decode()
            if img else '<div class="ink">%s</div>' % html.escape(name))
    doc = """<!doctype html><html><head><meta charset="utf-8"><style>
@page{size:%.2fpt %.2fpt;margin:0} html,body{margin:0;background:transparent}
.box{position:absolute;left:%.2fpt;bottom:%.2fpt;font-family:Helvetica,Arial,sans-serif;color:#13306b}
.ink{font-family:"Snell Roundhand","Brush Script MT",cursive;font-size:26pt;line-height:1}
.meta{font-size:7pt;color:#333;border-top:0.6pt solid #13306b;padding-top:2pt;margin-top:2pt}
</style></head><body><div class="box">%s<div class="meta">Signed electronically by %s on %s%s</div></div></body></html>""" % (
        wpt, hpt, x, y, mark, html.escape(name), date, (" &middot; doc " + html.escape(doc_id)) if doc_id else "")
    tmp = tempfile.mkdtemp()
    hp, op = os.path.join(tmp, "o.html"), os.path.join(tmp, "o.pdf")
    open(hp, "w").write(doc)
    subprocess.run([chrome(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--print-to-pdf=" + op,
                    "--default-background-color=00000000", "file://" + hp], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    overlay = PdfReader(op).pages[0]
    w = PdfWriter()
    w.append(r)
    w.pages[pno - 1].merge_page(overlay)
    with open(dst, "wb") as f:
        w.write(f)
    shutil.rmtree(tmp, ignore_errors=True)
    print("stamped page %d for %s" % (pno, name))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
