from rich.console import Console
from rich.table import Table
import argparse
import csv
from pathlib import Path
csv_path=Path("data")/"sample.csv"

def read_expenses(path):
    expense=[]
    try:
        with open(path, mode="r", newline="",encoding="utf-8") as file:
            reader=csv.DictReader(file)
            for row in reader:
                expense.append(row)
    except FileNotFoundError:
        print (f"Could not find file: {path}")
    return expense

def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Summarize expenses by category.")
    parser.add_argument("csv_file", type=Path, help="Path to the expenses CSV file")
    parser.add_argument("--month", default=None, help="Optional YYYY-MM filter")
    return parser.parse_args(argv)

def clean_expenses(rows):
    cleaned=[]
    for row in rows:
        new_row=dict(row)
        try:
            amount=float(row["amount"])
            if amount<0:
                continue
            new_row["amount"]=amount
            cleaned.append(new_row)
        except ValueError:
            print("few amounts are not correct.")
    return cleaned

def summarizebycate(rows):
    totals={}
    for row in rows:
        category=row["category"]
        amount=row["amount"]
        totals[category]=totals.get(category,0.0)+amount
    return totals


def filterbymonth(rows,month=None):
    if not month:
        return rows
    filtered=[]
    for row in rows:
        if row["date"].startswith(month):
            filtered.append(row)
    return filtered

def print_totals_table(totals, month=None):
    title = f"Expense Totals ({month})" if month else "Expense Totals (All)"
    table = Table(title=title)
    table.add_column("Category")
    table.add_column("Total", justify="right")
    for category, total in sorted(totals.items()):
        table.add_row(category, f"{total:.2f}")
    Console().print(table)

def main():
    args = parse_args()
    expenses = read_expenses(args.csv_file)
    cleaned_expenses = clean_expenses(expenses)
    filtered = filterbymonth(cleaned_expenses, args.month)
    totals = summarizebycate(filtered)
    print_totals_table(totals, args.month)
    

if __name__ == "__main__":
    main()
