# typed-drawn-signatures

## Goal

A visibly signed PDF where the mark, signer name and date sit exactly in the signature area, with the document hash logged.

## Steps

1. Get consent and identity first (email link, account) and log `viewed` in the audit trail.
2. Typed: `python3 code/stamp_signature.py in.pdf out.pdf --name 'Full Name' --page 1 --x 72 --y 100 --doc-id ID`.
3. Drawn: capture a PNG (canvas `toDataURL`), pass `--image sig.png`.
4. Log `signed` with `--doc out.pdf` in the audit trail (see audit-trail pack).
5. Verify text landed: `pdftotext out.pdf - | grep 'Signed electronically'`.

## Edge cases

- Script fonts differ per OS; the drawn PNG is identical everywhere.
- Coordinates are from the bottom-left in points.
- E-signature law differs by country (US ESIGN Act/UETA, EU eIDAS, Pakistan Electronic Transactions Ordinance 2002): a typed or drawn mark plus consent and an audit trail is a simple electronic signature; higher assurance needs certificate-based (PAdES) signatures. Confirm what the counterparty or court needs.

## Don'ts

- Don't store signer IDs, IPs or documents of real clients in this repo.
- Don't call a typed/drawn stamp a 'digital signature'; it is an electronic signature mark.
