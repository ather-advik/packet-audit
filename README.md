# packet-audit

A lightweight audit for newline-delimited JSON packet logs. Each valid record needs a nonnegative integer `sequence` and an ISO timestamp. The audit counts valid records and flags malformed records, repeated sequence numbers, forward gaps, and sequence regressions.

## Input example

```jsonl
{"sequence": 10, "timestamp": "2026-01-01T00:00:00Z"}
{"sequence": 12, "timestamp": "2026-01-01T00:00:01Z"}
```

```python
from packet_audit import audit

with open("packets.jsonl", encoding="utf-8") as stream:
    print(audit(stream))
```

Run `python -m unittest -v test_packet_audit.py` at the repository root.

Sequence checks follow file order, so an out-of-order record is reported as a regression. This tool checks record structure and sequence continuity only; it does not authenticate packets, verify payload integrity, or establish that timestamps are synchronized.

AI assistance contributed to parts of the implementation and documentation. Treat results as a diagnostic aid and review the input format for your system. See [LICENSE](LICENSE).
