# Evidence: typed-drawn-signatures

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check typed-drawn-signatures`.

## Checks

```yaml
checks:
  - name: fixture
    run: "mkdir -p outcome/out && python3 code/make_fixture.py outcome/out/in.pdf 'Service agreement (test)'"
  - name: stamp
    run: "python3 code/stamp_signature.py outcome/out/in.pdf outcome/out/signed.pdf --name 'Test Signer' --date 2026-12-01 --doc-id EX-001"
    timeout: 120
  - name: text-present
    run: "pdftotext outcome/out/signed.pdf - | tr -s ' \\n' ' '"
    expect_regex: "Signed electronically by Test Signer on 2026-12-01"
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T10:11:50 | self-hosted-esign | default | darwin-a8f040c2 | PASS | 10.26 |
| 2026-12-04T17:57:02 | self-hosted-esign | default | darwin-a8f040c2 | PASS | 3.95 |
| 2026-12-04T17:57:11 | self-hosted-esign | default | darwin-a8f040c2 | PASS | 9.18 |
| 2026-12-04T17:57:16 | self-hosted-esign | default | darwin-a8f040c2 | PASS | 4.9 |
| 2026-12-04T18:08:53 | self-hosted-esign | default | darwin-a8f040c2 | PASS | 6.13 |
| 2026-12-04T18:08:58 | self-hosted-esign | default | darwin-a8f040c2 | PASS | 4.65 |
| 2026-12-04T18:09:01 | self-hosted-esign | default | darwin-a8f040c2 | PASS | 3.33 |

