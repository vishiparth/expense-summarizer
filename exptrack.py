import csv
from pathlib import Path
csv_path=Path("data")/"sample.csv"

def read_expenses(path):
    expense=[]
    with open(path, mode="r", newline="",encoding="utf-8") as file:
        reader=csv.DictReader(file)
        for row in reader:
            expense.append(row)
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
        
def main():
    expenses=read_expenses(csv_path)
    cleaned_expenses=clean_expenses(expenses)
    print(expenses)
    print(cleaned_expenses)

if __name__ == "__main__":
    main()
