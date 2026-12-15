#!/usr/bin/env python3
"""Print one reusable spreadsheet formula entry and save it to /output/entry.txt."""

import os

ENTRY = """CUSTOMER TOTALS, SORTED — NO PIVOT TABLE
Google Sheets: header row 1, customer in A, amount in B. Paste in D2; it spills one ranked total per customer and updates as orders grow:
=LET(d,FILTER(A2:B,A2:A<>""),u,UNIQUE(INDEX(d,,1)),t,MAP(u,LAMBDA(x,SUMIF(INDEX(d,,1),x,INDEX(d,,2)))),SORT(HSTACK(u,t),2,FALSE))

Example input (A:B)     Result (D:E)
Ana | 40                 Cia | 60
Ben | 25                 Ana | 55
Ana | 15                 Ben | 30
Cia | 60
Ben | 5

When to use: a messy, growing order list needs ranked per-customer totals without rebuilding a pivot or writing one SUMIF per name.

Error checklist:
- Wrong range: start at A2:B, excluding the header.
- Text amounts ("$40", "40" as text) count as 0 — store plain numbers, add currency formatting after.
- Blank names are filtered out; blank amounts add 0.
- #REF!: clear anything blocking the D:E spill area.
- "Ana " (trailing space) is a separate customer — trim names.
"""


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
