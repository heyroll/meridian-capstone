"""Pull population and median household income for every California county.

Source: U.S. Census Bureau, American Community Survey 5-year estimates.
Run from anywhere: .venv/Scripts/python workshop-03/pulls/census_counties.py
"""

import csv
import os
import sys
from pathlib import Path
from urllib.parse import unquote

import requests
from dotenv import load_dotenv

REPO = Path(__file__).resolve().parents[2]
OUT = REPO / "workshop-03" / "data" / "census_counties.csv"

YEAR = 2024  # covers 2020-2024; newest ACS 5-year when checked on 2026-12-19
URL = f"https://api.census.gov/data/{YEAR}/acs/acs5"
FIELDS = {
    "NAME": "county_name",
    "B01003_001E": "total_population",
    "B19013_001E": "median_household_income",  # in YEAR dollars
    "state": "state_fips",
    "county": "county_fips",
}
EXPECTED_COUNTIES = 58


def main():
    load_dotenv(REPO / ".env")
    key = os.environ.get("CENSUS_API_KEY", "").strip()
    if not key:
        sys.exit("CENSUS_API_KEY is missing from .env")

    params = {
        "get": "NAME,B01003_001E,B19013_001E",
        "for": "county:*",
        "in": "state:06",
    }

    # Build the printable address with a placeholder, so the key is never in it.
    shown = requests.Request("GET", URL, params={**params, "key": "KEY"}).prepare()
    print("Request:", unquote(shown.url))

    # Error messages from requests can contain the full address, including the
    # key, so report only the type of error.
    try:
        response = requests.get(URL, params={**params, "key": key}, timeout=60)
    except requests.RequestException as error:
        sys.exit(f"Request failed: {type(error).__name__}")
    if response.status_code != 200:
        sys.exit(f"Request failed: HTTP {response.status_code}")
    try:
        header, *rows = response.json()
    except ValueError:
        sys.exit("The reply was not data. The key may be invalid or not activated.")

    if len(rows) != EXPECTED_COUNTIES:
        sys.exit(f"Expected {EXPECTED_COUNTIES} counties, got {len(rows)}. Nothing saved.")

    records = [dict(zip(header, row)) for row in rows]
    records.sort(key=lambda r: r["county"])

    # Census uses null or large negative codes when there is no estimate.
    # Report them, but save exactly what was returned.
    for record in records:
        for field in ("B01003_001E", "B19013_001E"):
            if record[field] is None or int(record[field]) < 0:
                print(f"No estimate: {record['NAME']} {field} = {record[field]}")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["year", *FIELDS.values()])
        for record in records:
            writer.writerow([YEAR, *(record[field] for field in FIELDS)])
    print(f"Saved {len(records)} rows to {OUT.relative_to(REPO).as_posix()}")


if __name__ == "__main__":
    main()
