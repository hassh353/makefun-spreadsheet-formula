[![make.fun · u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/hassh353/makefun-spreadsheet-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/hassh353/makefun-spreadsheet-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

# One Spreadsheet Formula That Saves an Hour

A single Google Sheets formula that turns a messy order list (repeated customer names in column A, amounts in column B) into a self-updating, ranked table of totals per customer — no pivot table, no helper column, no one-SUMIF-per-name upkeep. It combines `LET`, `FILTER`, `UNIQUE`, `MAP`/`LAMBDA`, `SUMIF`, `HSTACK`, and `SORT` so the result spills automatically and re-ranks itself as new orders are appended.

`main.py` prints the entry (formula, worked example table, when-to-use line, and error checklist) and writes the same UTF-8 text to `/output/entry.txt`.

## Run it

```bash
python3 main.py
```

<sub>Entered on [make.fun](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684) — One Spreadsheet Formula That Saves an Hour.</sub>
