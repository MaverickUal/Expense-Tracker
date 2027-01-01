# Expense Tracker

**Quick start** · Run `python3 tracker.py list` on macOS or Linux, or `py tracker.py list` on Windows, to check the ledger without adding a transaction. The [Python script](tracker.py) runs locally in a terminal.

Record spending from the command line with Python 3.8+ and its standard library.

Open a terminal in the extracted folder containing tracker.py. On Windows run

```bat
py tracker.py add 12.50 food "lunch"
py tracker.py list
py tracker.py total
```

Use python3 instead of py on macOS or Linux. The example saves a real entry.
Use one currency throughout. Enter positive amounts with up to two decimal places.
Quote multiword categories and notes. Notes are optional.

- **add** uses your computer's local date and converts categories to lowercase.
- **list** shows all dates in entry order.
- **total** groups the current calendar month's spending by category and shows the grand total.

The CSV sits beside tracker.py and is created on the first add if missing.
Git ignores it. Back it up separately and leave it out of shared ZIPs once it contains personal data.
