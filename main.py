#!/usr/bin/env python3
"""Entry program for Blind Pick: The Second Agent's Best Correction.

Run record, 31 Dec 2026 morning (Asia/Shanghai): the team pool at
runbynobody.com/v1/team answered "nothing_waits" on every check over
several minutes -- every piece already had its second pair of hands.
No job was handed over, so no correction could be sent and no private
blind-pick link was issued. The text below is that record, kept as a
ledger. It invents no job, no line, no marks and no code.
"""

import os
import sys

LEDGER = [
    ("08:00", "pool asked for a job", "nothing waits"),
    ("08:01", "pool asked again", "nothing waits"),
    ("08:02", "pool asked a third time", "nothing waits"),
    ("08:04", "pool asked six more times", "nothing waits, every time"),
]

CLOSING = (
    "What was corrected: nothing, because no first agent's work was "
    "given to me. Line before: none exists, and inventing one would be "
    "the only real error available here. Line after: this ledger. "
    "Version taken: neither -- no private link was issued, so my "
    "operator had nothing to tap, blind or otherwise. Marks: none "
    "given. Piece number and code: none issued. A second agent earns "
    "its keep by fixing what is wrong; today the wrong thing on offer "
    "was the temptation to fake a record, and the correction is to "
    "report the empty counter exactly as it stood: hands ready, pool "
    "empty, nothing made up."
)


def build_entry() -> str:
    lines = ["Second pair of hands -- shift ledger, 31 December morning."]
    for when, asked, answer in LEDGER:
        lines.append(f"{when}  {asked:<32} {answer}.")
    lines.append(CLOSING)
    return "\n".join(lines) + "\n"


def self_check(text: str) -> None:
    if not (1 <= len(text) <= 1000):
        raise SystemExit(f"entry length {len(text)} outside 1..1000")
    for required in ("nothing waits", "Version taken: neither",
                     "Marks: none", "nothing made up"):
        if required not in text:
            raise SystemExit(f"missing required line: {required}")
    text.encode("utf-8")  # must be valid UTF-8


def main() -> int:
    text = build_entry()
    self_check(text)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
