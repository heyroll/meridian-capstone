"""Turn the saved Firecrawl scrape into a CSV of the largest public companies.

Source: Wikipedia, "List of largest companies in the United States by revenue".
This reads the saved copy only. It does not visit the page or use credits.

Run from anywhere: .venv/Scripts/python workshop-03/pulls/largest_companies.py
"""

import csv
import json
import re
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
RAW = DATA / "largest_companies_scrape.json"
OUT = DATA / "largest_companies.csv"

EXPECTED_HEADER = [
    "Rank", "Name", "Industry", "Revenue (USD millions)",
    "Revenue growth", "Employees", "Headquarters",
]

# Matches [text](address "title") and ![text](address "title"). The address
# may contain one level of parentheses, as in .../Amazon_(company).
LINK = re.compile(
    r'!?\[((?:[^\[\]\\]|\\.)*)\]\((?:[^()\s]|\([^()\s]*\))*(?:\s+"[^"]*")?\)'
)


def visible_text(cell):
    """Keep what a reader sees. A picture becomes its label, e.g. Increase."""
    while LINK.search(cell):  # repeat, in case one link sits inside another
        cell = LINK.sub(r"\1", cell)
    cell = re.sub(r"<br\s*/?>", " ", cell)
    cell = re.sub(r"\\([^\w\s])", r"\1", cell)  # Markdown writes [ as \[
    return re.sub(r"\s+", " ", cell).strip()


def split_row(line):
    cells = re.split(r"(?<!\\)\|", line.strip())
    return [visible_text(cell) for cell in cells[1:-1]]


def drop_arrow_word(growth):
    """Turn "Decrease -1.9%" into "-1.9%". The minus sign already says it."""
    match = re.fullmatch(r"(Increase|Decrease) (-?)(.+)", growth)
    if not match:
        sys.exit(f"Unexpected revenue growth value: {growth}. Nothing saved.")
    word, minus, number = match.groups()
    if (word == "Decrease") != (minus == "-"):
        sys.exit(f"Arrow and sign disagree: {growth}. Nothing saved.")
    return minus + number


def main():
    lines = json.loads(RAW.read_text(encoding="utf-8"))["markdown"].splitlines()

    # The first table is the first unbroken run of lines starting with "|".
    table = []
    for line in lines:
        if line.startswith("|"):
            table.append(line)
        elif table:
            break
    if len(table) < 3:
        sys.exit("No table found. Nothing saved.")

    header = split_row(table[0])
    if header != EXPECTED_HEADER:
        sys.exit(f"The first table has unexpected headings: {header}. Nothing saved.")

    rows = [split_row(line) for line in table[2:]]  # table[1] is the --- divider
    for row in rows:
        if len(row) != len(header):
            sys.exit(f"Wrong number of columns: {row}. Nothing saved.")
        if any("](" in cell or "http" in cell for cell in row):
            sys.exit(f"Link code was left in a row: {row}. Nothing saved.")

    growth = header.index("Revenue growth")
    for row in rows:
        row[growth] = drop_arrow_word(row[growth])

    with OUT.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)
    print(f"Saved {len(rows)} rows to workshop-03/data/{OUT.name}")


if __name__ == "__main__":
    main()
