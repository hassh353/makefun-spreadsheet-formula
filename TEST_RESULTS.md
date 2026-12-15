# Test Results

Command: `python3 main.py` (run in this folder), output captured and checked with a small Python gate script.

## First draft
- Exit code: 0
- Output length: 1092 characters — FAILED the 1–1000 character gate.
- `/output/entry.txt` written and identical to stdout.

## After revision (tightened entry text in main.py)
- Exit code: 0
- Output length: 940 characters — PASS (gate 1–1000, target 850–980).
- `/output/entry.txt` exists, UTF-8, identical to stdout: PASS.
- Four required parts present: PASS
  1. Copy-paste formula containing LET/FILTER/UNIQUE/MAP/LAMBDA/SUMIF/HSTACK/SORT.
  2. Example input table (A:B) and spilled result (D:E).
  3. "When to use:" line.
  4. Error checklist with 5 items (wrong range, text amounts, blanks, #REF! spill block, trailing-space names).
- Example arithmetic verified independently in Python: Ana 40+15=55, Ben 25+5=30, Cia 60 → sorted Cia 60, Ana 55, Ben 30, matching the entry table: PASS.

Note: the Google Sheets formula itself was checked by construction (documented Sheets functions and argument order); it was not executed inside Google Sheets from this environment.
