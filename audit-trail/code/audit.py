#!/usr/bin/env python3
"""Hash-chained audit trail for a signing flow (JSON lines). Stdlib only.

usage: audit.py log  <trail.jsonl> <event> <actor> [--doc file.pdf] [--note TEXT]
       audit.py verify <trail.jsonl> [--doc final.pdf]
Each entry: {ts, event, actor, doc_sha256?, note?, prev, hash}; hash = sha256(prev + canonical entry).
verify recomputes the chain (any edited/removed line breaks it) and, with --doc, checks the last doc hash.
Events used: created, sent, viewed, signed, completed, voided. Actor = email or role (no IPs of private people in shared repos).
"""
import datetime
import hashlib
import json
import sys


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(65536), b""):
            h.update(b)
    return h.hexdigest()


def canon(e):
    return json.dumps({k: e[k] for k in sorted(e) if k != "hash"}, sort_keys=True, separators=(",", ":"))


def read(p):
    try:
        return [json.loads(l) for l in open(p) if l.strip()]
    except FileNotFoundError:
        return []


def main(a):
    if len(a) < 2 or a[0] not in ("log", "verify"):
        print(__doc__)
        return 2
    trail = a[1]
    doc = a[a.index("--doc") + 1] if "--doc" in a else None
    rows = read(trail)
    if a[0] == "log":
        e = {"ts": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), "event": a[2], "actor": a[3],
             "prev": rows[-1]["hash"] if rows else "0" * 64}
        if doc:
            e["doc_sha256"] = sha(doc)
        if "--note" in a:
            e["note"] = a[a.index("--note") + 1]
        e["hash"] = hashlib.sha256((e["prev"] + canon(e)).encode()).hexdigest()
        with open(trail, "a") as f:
            f.write(json.dumps(e, sort_keys=True) + "\n")
        print("logged", e["event"], e["hash"][:12])
        return 0
    prev = "0" * 64
    for i, e in enumerate(rows):
        if e.get("prev") != prev or hashlib.sha256((prev + canon(e)).encode()).hexdigest() != e.get("hash"):
            print("BROKEN at entry %d (%s)" % (i + 1, e.get("event")))
            return 1
        prev = e["hash"]
    if doc:
        last = [e for e in rows if e.get("doc_sha256")]
        if not last or last[-1]["doc_sha256"] != sha(doc):
            print("DOC MISMATCH: final document differs from the last logged hash")
            return 1
    print("OK %d entries" % len(rows))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
