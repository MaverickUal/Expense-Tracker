"""A small local expense log."""
import argparse
import csv
import re
from collections import defaultdict
from datetime import date
from decimal import Decimal
from pathlib import Path

DATA = Path(__file__).resolve().with_name("expenses.csv")
HEADER = ["date", "amount", "category", "note"]


def add(args):
    category = args.category.strip().lower()
    if not category:
        raise ValueError("Enter a category.")
    if not re.fullmatch(r"[0-9]{1,15}(?:\.[0-9]{1,2})?", args.amount):
        raise ValueError("Use a positive amount like 12.50 with up to two decimal places.")
    amount = Decimal(args.amount)
    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")
    with DATA.open("a", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        if stream.tell() == 0:
            writer.writerow(HEADER)
        writer.writerow([date.today(), f"{amount:.2f}", category, args.note])
    print(f"Saved {amount:.2f} under {category}.")


def expenses():
    if not DATA.exists():
        return
    with DATA.open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.reader(stream)
        if next(reader, HEADER) != HEADER:
            raise ValueError("Unexpected CSV header.")
        for row in reader:
            if row:
                day, amount, category, note = row
                yield date.fromisoformat(day), Decimal(amount), category, note


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    entry = commands.add_parser("add", help="Save an expense for today")
    entry.add_argument("amount")
    entry.add_argument("category")
    entry.add_argument("note", nargs="?", default="")
    commands.add_parser("list", help="Show all expenses")
    commands.add_parser("total", help="Show this month's totals by category")
    args = parser.parse_args()
    if args.command == "add":
        return add(args)
    if args.command == "list":
        print("Date              Amount  Category          Note")
        for day, amount, category, note in expenses():
            print(f"{day}  {amount:12.2f}  {category:16}  {note}")
        return

    month = date.today().replace(day=1)
    totals = defaultdict(Decimal)
    for day, amount, category, _ in expenses():
        if day.replace(day=1) == month:
            totals[category] += amount
    print(month.strftime("%B %Y"))
    for category, amount in sorted(totals.items()):
        print(f"{category:16} {amount:12.2f}")
    print(f"{'Total':16} {sum(totals.values()):12.2f}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, csv.Error, ArithmeticError) as error:
        raise SystemExit(f"Error: {error}")
