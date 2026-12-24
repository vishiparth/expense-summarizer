# Expense Tracker (`exptrack.py`)

A command-line expense summarizer built with Python's standard library (`csv`, `argparse`, `pathlib`) and `rich` for terminal table output.

## Features
- Reads expense rows from a CSV file (`date`, `category`, `amount`, `description`).
- Cleans data by skipping non-numeric, blank, or negative amounts.
- Optionally filters expenses by month (`YYYY-MM`).
- Aggregates totals per category and prints a formatted `rich` table.
- Handles missing CSV files cleanly with a friendly message.

## Setup
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Usage
```powershell
python exptrack.py data/sample.csv
python exptrack.py data/sample.csv --month 2026-12
```

## Example Output
```text
           Expense Totals (2026-12)
┏━━━━━━━━━━┳━━━━━━━━┓
┃ Category ┃  Total ┃
┡━━━━━━━━━━╇━━━━━━━━┩
┃ food     ┃ 910.00 ┃
└──────────┴────────┘
```

## Tests
```powershell
python -m pytest
```