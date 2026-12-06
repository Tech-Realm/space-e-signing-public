# Evidence: audit-trail

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check audit-trail`.

## Checks

```yaml
checks:
  - name: fixture
    run: "mkdir -p outcome/out && rm -f outcome/out/t.jsonl && python3 ../typed-drawn-signatures/code/make_fixture.py outcome/out/d.pdf 'Audit test'"
  - name: log
    run: "python3 code/audit.py log outcome/out/t.jsonl created a@example.com --doc outcome/out/d.pdf && python3 code/audit.py log outcome/out/t.jsonl signed b@example.com --doc outcome/out/d.pdf"
  - name: verify-ok
    run: "python3 code/audit.py verify outcome/out/t.jsonl --doc outcome/out/d.pdf"
    expect_stdout: "OK 2 entries"
  - name: tamper-detected
    run: "sed 's/b@example.com/c@example.com/' outcome/out/t.jsonl > outcome/out/t2.jsonl && python3 code/audit.py verify outcome/out/t2.jsonl"
    expect_exit: 1
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T10:11:39 | local-pypdf | default | darwin-a8f040c2 | PASS | 0.43 |
| 2026-12-04T17:56:55 | local-pypdf | default | darwin-a8f040c2 | PASS | 0.55 |
| 2026-12-04T17:56:56 | local-pypdf | default | darwin-a8f040c2 | PASS | 0.89 |
| 2026-12-04T17:56:57 | local-pypdf | default | darwin-a8f040c2 | PASS | 1.09 |
| 2026-12-04T18:08:40 | local-pypdf | default | darwin-a8f040c2 | PASS | 0.55 |
| 2026-12-04T18:08:40 | local-pypdf | default | darwin-a8f040c2 | PASS | 0.57 |
| 2026-12-04T18:08:41 | local-pypdf | default | darwin-a8f040c2 | PASS | 0.61 |

