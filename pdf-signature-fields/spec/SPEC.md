# pdf-signature-fields

## Goal

A PDF with named, correctly placed signature fields that signing tools (Adobe, pyHanko, Documenso, DocuSeal) recognise.

## Steps

1. Find the signature spot on each page (points from bottom-left; A4 = 595 x 842).
2. `python3 code/add_sig_field.py in.pdf out.pdf --name Client --page 2 --rect 72,100,272,150` (repeat per signer).
3. `python3 code/list_sig_fields.py out.pdf` lists fields and whether each has a value (/V).
4. Open in a PDF reader: the field shows as a signature box.

## Edge cases

- Adding fields after a document is digitally signed invalidates that signature: add all fields first.
- Some viewers hide empty signature widgets without an appearance stream; the field still exists.

## Don'ts

- Don't store signer IDs, IPs or documents of real clients in this repo.
- Don't call a typed/drawn stamp a 'digital signature'; it is an electronic signature mark.
