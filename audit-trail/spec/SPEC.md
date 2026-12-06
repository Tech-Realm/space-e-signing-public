# audit-trail

## Goal

Evidence of who did what and when, where any edited or deleted entry, or a swapped final PDF, is detected.

## Steps

1. `python3 code/audit.py log trail.jsonl created sender@example.com --doc draft.pdf`.
2. Log sent / viewed / signed (with `--doc` after each change to the PDF) / completed.
3. `python3 code/audit.py verify trail.jsonl --doc final.pdf` before sending the completed copy.
4. Attach the trail (or a rendered certificate of completion) to the final PDF package.

## Edge cases

- Clock skew between machines: use UTC timestamps from one server.
- The chain proves integrity, not identity; identity comes from the login/email step.

## Don'ts

- Don't store signer IDs, IPs or documents of real clients in this repo.
- Don't call a typed/drawn stamp a 'digital signature'; it is an electronic signature mark.
- Don't rewrite a trail to fix a typo; append a correction event.
