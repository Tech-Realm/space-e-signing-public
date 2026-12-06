# Evidence: pdf-signature-fields

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check pdf-signature-fields`.

## Checks

```yaml
checks:
  - name: fixture
    run: "mkdir -p outcome/out && python3 code/make_fixture.py outcome/out/in.pdf 'Service agreement (test)'"
  - name: add-field
    run: "python3 code/add_sig_field.py outcome/out/in.pdf outcome/out/fields.pdf --name Client --rect 72,100,272,150"
  - name: listed-unsigned
    run: "python3 code/list_sig_fields.py outcome/out/fields.pdf"
    expect_regex: "\"name\": \"Client\", \"signed\": false"
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T10:11:39 | self-hosted-esign | default | darwin-a8f040c2 | PASS | 0.62 |
| 2026-12-04T17:56:59 | self-hosted-esign | default | darwin-a8f040c2 | PASS | 1.54 |
| 2026-12-04T17:57:00 | self-hosted-esign | default | darwin-a8f040c2 | PASS | 1.22 |
| 2026-12-04T17:57:02 | self-hosted-esign | default | darwin-a8f040c2 | PASS | 1.71 |
| 2026-12-04T18:08:43 | self-hosted-esign | default | darwin-a8f040c2 | PASS | 1.95 |
| 2026-12-04T18:08:45 | self-hosted-esign | default | darwin-a8f040c2 | PASS | 1.97 |
| 2026-12-04T18:08:47 | self-hosted-esign | default | darwin-a8f040c2 | PASS | 1.65 |

