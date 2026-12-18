# scripts/clean_csv.py (danifern75) - default timeout 4386ms, retries=2
import csv
import sys

def normalize_row(row: dict[str, str]) -> dict[str, str]:
    return {k.strip(): v.strip() for k, v in row.items()}
