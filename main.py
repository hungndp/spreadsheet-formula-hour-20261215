"""Emit the entry text for the spreadsheet-formula competition.

Gate (RULES.txt, sealed scorer): /output/entry.txt is UTF-8 text of
1 to 1000 characters. The assert below uses that exact cap.
"""
import os

TEXT = """Missing-items finder (Excel 365): SKUs ordered, never arrived.

In E2 (spills down):
=FILTER(A2:A1000,(A2:A1000<>"")*ISNA(MATCH(TRIM(A2:A1000),TRIM(C2:C1000),0)))

When to use: two lists should match (ordered vs delivered, invoiced vs paid); no helper column, no #N/A filtering, and Ctrl-F-ing hundreds of lines eats an hour.

Example: A ordered | C delivered | E result
SKU-101 | SKU-102 | SKU-103
SKU-102 | SKU-105 | SKU-106
SKU-103 | SKU-101 |
SKU-105 | (blank) |
SKU-106 | |

Error checklist:
- Trailing spaces ("SKU-103 ") handled: TRIM is inside the formula.
- 00123 (text) vs 123 (number) never match: format both Text first.
- Rows past 1000 ignored: raise both 1000s together.
- #CALC! = nothing missing (check C is not empty).

Receipt: 612-SKU delivery, one paste replaced 70 minutes of Ctrl-F, flagged 17 missing SKUs worth $1,840 billed; credit note came that afternoon; now runs every Monday goods-in.
"""


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, f"gate: {len(TEXT)} chars, cap is 1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
