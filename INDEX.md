<!-- lp:generated:start -->
# E-signing (public packs): pack index

Space `e-signing-public` · category documents-research · visibility public-approved · owner waleed

## documents-research

### audit-trail 1.0.0

Hash-chained JSONL audit trail for signing (created, sent, viewed, signed, completed) with document hashes and a verifier.

Goal: Evidence of who did what and when, where any edited or deleted entry, or a swapped final PDF, is detected.

- path: `audit-trail/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 4/4 via local-pypdf · reliability 7/7

### pdf-signature-fields 1.0.0

Add empty signature fields (/FT /Sig) to a PDF where each signer should sign, and list fields + signed state.

Goal: A PDF with named, correctly placed signature fields that signing tools (Adobe, pyHanko, Documenso, DocuSeal) recognise.

- path: `pdf-signature-fields/`
- keys: none
- tools: python3, pypdf
- tested with: claude-opus-4
- checks: L2 test-verified · 3/3 via self-hosted-esign · reliability 7/7

### typed-drawn-signatures 1.0.0

Stamp a typed (script font) or drawn (PNG) signature with name, date and doc id onto a PDF page.

Goal: A visibly signed PDF where the mark, signer name and date sit exactly in the signature area, with the document hash logged.

- path: `typed-drawn-signatures/`
- keys: none
- tools: python3, pypdf, chrome, pdftotext
- tested with: claude-opus-4
- checks: L2 test-verified · 3/3 via self-hosted-esign · reliability 7/7
<!-- lp:generated:end -->
