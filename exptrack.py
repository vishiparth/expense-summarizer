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


def main():
    expenses=read_expenses(csv_path)
    cleaned_expenses=clean_expenses(expenses)
    totals1=summarizebycate(cleaned_expenses)
    print(totals1)
    filtered=filterbymonth(cleaned_expenses,"2026-12")
    totals2=summarizebycate(filtered)
    print(expenses)
    print(cleaned_expenses)
    print(totals2)
    

if __name__ == "__main__":
    main()
