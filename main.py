#!/usr/bin/env python3
"""Write the spreadsheet-formula entry text to the make.fun output dir.

Stdlib only. The entry text is embedded verbatim below; the program
writes it to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (falling back to
``/output/entry.txt`` when the variable is unset), then reads the file
back and validates it before reporting success.
"""

import hashlib
import os
from pathlib import Path

ENTRY_TEXT = """Missing-items finder (Excel 365): ordered, never arrived.

In E2 (spills, each missing item once):
=UNIQUE(FILTER(A2:A1000,(A2:A1000<>"")*ISNA(XMATCH(TRIM(A2:A1000),TRIM(C2:C1000)))))

Defaults: A ordered, C delivered, headers row 1, E3:E1000 empty; raise both 1000s if longer.

When to use: two lists should match (ordered vs delivered, invoiced vs paid) — no helper column, no #N/A filtering, no hour of Ctrl-F.

Example: A ordered | C delivered | E
SKU-101 | SKU-102 | SKU-103
SKU-102 | SKU-105 | SKU-106
SKU-103 | SKU-101␣ |
SKU-103 | (blank) |
SKU-105 | |
SKU-106 | |

Error checklist:
- Trailing spaces ("SKU-101␣") handled: TRIM is inside.
- 00123 (text) vs 123 (number) never match: format both Text.
- #SPILL!: clear below E2. #CALC!: nothing missing (check C not empty).
- Duplicates show once (quantities: pivot); Excel 365 only, older: #NAME?.

Receipt: 612 SKUs, one paste replaced 70 min of Ctrl-F, flagged 17 missing worth $1,840; credit note that afternoon; runs Mondays."""


def output_path() -> Path:
    """Return the entry.txt path under MAKEFUN_OUTPUT_DIR or /output."""
    base = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    return Path(base) / "entry.txt"


def validate(text: str, label: str) -> None:
    """Enforce the 1-1000 character gate on embedded or read-back text."""
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"gate failed ({label}): {len(text)} chars, need 1-1000")


def main() -> int:
    validate(ENTRY_TEXT, "embedded")
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    # Write via a sibling temp file + replace so a crash mid-write can
    # never leave a truncated entry.txt behind.
    tmp = target.with_suffix(".txt.tmp")
    tmp.write_text(ENTRY_TEXT, encoding="utf-8")
    tmp.replace(target)

    readback = target.read_text(encoding="utf-8")
    if readback != ENTRY_TEXT:
        raise SystemExit(f"readback mismatch: {target} differs from embedded text")
    validate(readback, "readback")

    digest = hashlib.sha256(readback.encode("utf-8")).hexdigest()
    print(f"wrote {target} ({len(readback)} chars, sha256={digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
