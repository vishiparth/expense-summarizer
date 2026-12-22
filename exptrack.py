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
def main():
    expenses=read_expenses(csv_path)
    print(expenses)
if __name__ == "__main__":
    main()
