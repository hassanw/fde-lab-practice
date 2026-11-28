#!/usr/bin/env python3
"""Generate messy CSV test files for kata 01.

Every file is made up. Names, emails and amounts come from small fixed lists
and a seeded random generator, so the same seed always gives the same bytes.

Usage:
    python3 generate_messy_csv.py --out ../data
    python3 generate_messy_csv.py --out /tmp/big --rows 50000 --seed 7
"""
from __future__ import annotations

import argparse
import csv
import io
import random
from pathlib import Path

FIRST = ["Amira", "Ben", "Chen", "Dana", "Elif", "Farid", "Grace", "Hugo",
         "Ines", "Jonas", "Kofi", "Lena", "Mateo", "Noor", "Omar", "Priya"]
LAST = ["Ahmed", "Brown", "Costa", "Diallo", "Evans", "Fischer", "Garcia",
        "Haddad", "Ito", "Jensen", "Khan", "Lopez", "Moreau", "Nakamura"]
CITIES = ["Toronto", "Riyadh", "London", "Singapore", "Dubai", "Doha",
          "Vancouver", "Austin"]
NULLS = ["", "N/A", "null", "NULL", "-", "none"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
HEADER = ["id", "name", "email", "city", "signup_date", "amount"]


def person(rng: random.Random, i: int) -> dict[str, str]:
    first, last = rng.choice(FIRST), rng.choice(LAST)
    return {
        "id": str(1000 + i),
        "name": f"{first} {last}",
        "email": f"{first}.{last}{i}@example.com".lower(),
        "city": rng.choice(CITIES),
        "signup_date": f"2026-{rng.randint(1, 12):02d}-{rng.randint(1, 28):02d}",
        "amount": f"{rng.uniform(5, 900):.2f}",
    }


def to_csv(rows: list[list[str]], line_end: str = "\n") -> str:
    buf = io.StringIO()
    csv.writer(buf, lineterminator=line_end).writerows(rows)
    return buf.getvalue()


def clean_basic(rng, n):
    rows = [HEADER] + [list(person(rng, i).values()) for i in range(n)]
    return to_csv(rows)


def quoted_fields(rng, n):
    """Commas, quotes and newlines inside quoted fields."""
    rows = [HEADER]
    for i in range(n):
        p = person(rng, i)
        if i % 4 == 0:
            p["name"] = f'{p["name"].split()[1]}, {p["name"].split()[0]}'  # comma
        if i % 4 == 1:
            p["name"] = p["name"].replace(" ", ' "Sam" ', 1)  # embedded quotes
        if i % 4 == 2:
            p["city"] = f'{p["city"]}\nUnit 4'  # newline in a field
        rows.append(list(p.values()))
    return to_csv(rows)


def duplicate_headers(rng, n):
    """Same column twice, plus headers that only differ by case or spaces."""
    header = ["id", "Name", "email", " email ", "City", "city", "signup_date", "amount"]
    rows = [header]
    for i in range(n):
        p = person(rng, i)
        alt = p["email"] if i % 3 else f"alt{i}@example.com"
        rows.append([p["id"], p["name"], p["email"], alt, p["city"],
                     p["city"].upper(), p["signup_date"], p["amount"]])
    return to_csv(rows)


def empty(rng, n):
    return ""


def header_only(rng, n):
    return to_csv([HEADER])


def header_only_no_newline(rng, n):
    return ",".join(HEADER)


def whitespace_and_blanks(rng, n):
    """Padding, blank lines and trailing whitespace-only lines."""
    lines = [",".join(f" {h} " for h in HEADER)]
    for i in range(n):
        p = person(rng, i)
        lines.append(",".join(f"  {v}  " if i % 2 else v for v in p.values()))
        if i % 5 == 0:
            lines.append("")
        if i % 7 == 0:
            lines.append("   ")
    return "\n".join(lines) + "\n\n\n"


def bom_crlf(rng, n):
    """UTF-8 BOM at the start and Windows line endings."""
    rows = [HEADER] + [list(person(rng, i).values()) for i in range(n)]
    return "﻿" + to_csv(rows, line_end="\r\n")


def ragged_rows(rng, n):
    """Rows with too few or too many fields."""
    rows = [HEADER]
    for i in range(n):
        vals = list(person(rng, i).values())
        if i % 6 == 1:
            vals = vals[:-2]
        elif i % 6 == 4:
            vals = vals + ["extra", "stuff"]
        rows.append(vals)
    return to_csv(rows)


def duplicates_and_nulls(rng, n):
    """Exact duplicate rows, duplicate ids with different data, null tokens."""
    rows = [HEADER]
    for i in range(n):
        p = person(rng, i)
        if i % 4 == 0:
            p[rng.choice(["city", "amount", "signup_date"])] = rng.choice(NULLS)
        rows.append(list(p.values()))
        if i % 5 == 0:
            rows.append(list(p.values()))  # exact duplicate
        if i % 9 == 0:
            q = person(rng, i)  # same id, different person
            rows.append(list(q.values()))
    return to_csv(rows)


def mixed_formats(rng, n):
    """Dates and amounts written several ways."""
    rows = [HEADER]
    for i in range(n):
        p = person(rng, i)
        y, m, d = p["signup_date"].split("-")
        p["signup_date"] = [f"{y}-{m}-{d}", f"{d}/{m}/{y}", f"{m}/{d}/{y}",
                            f"{y}{m}{d}", f"{int(d)} {MONTHS[int(m) - 1]} {y}"][i % 5]
        amt = float(p["amount"])
        p["amount"] = [f"{amt:.2f}", f"${amt:,.2f}", f"{amt:.2f} SAR",
                       f"{amt:,.2f}".replace(",", " "), str(int(amt))][i % 5]
        rows.append(list(p.values()))
    return to_csv(rows)


def other_delimiter(rng, n):
    """Semicolon-delimited, with decimal commas, as some European exports are."""
    rows = [HEADER]
    for i in range(n):
        p = person(rng, i)
        p["amount"] = p["amount"].replace(".", ",")
        rows.append(list(p.values()))
    buf = io.StringIO()
    csv.writer(buf, delimiter=";", lineterminator="\n").writerows(rows)
    return buf.getvalue()


def latin1(rng, n):
    """Not UTF-8. Returned as bytes."""
    rows = [HEADER]
    for i in range(n):
        p = person(rng, i)
        if i % 3 == 0:
            p["name"] = p["name"].replace("e", "é", 1)
        if i % 4 == 0:
            p["city"] = "Montréal"
        rows.append(list(p.values()))
    return to_csv(rows).encode("latin-1")


FILES = {
    "01_clean_basic.csv": (clean_basic, "Baseline. A correct cleaner should change nothing."),
    "02_quoted_fields.csv": (quoted_fields, "Commas, double quotes and newlines inside quoted fields."),
    "03_duplicate_headers.csv": (duplicate_headers, "Repeated column names, some differing only by case or spaces."),
    "04_empty.csv": (empty, "Zero bytes."),
    "05_header_only.csv": (header_only, "Header row and nothing else."),
    "06_header_only_no_newline.csv": (header_only_no_newline, "Header row with no trailing newline."),
    "07_whitespace_and_blanks.csv": (whitespace_and_blanks, "Padded values, blank lines, whitespace-only lines."),
    "08_bom_crlf.csv": (bom_crlf, "UTF-8 byte order mark and CRLF line endings."),
    "09_ragged_rows.csv": (ragged_rows, "Some rows have too few fields, some too many."),
    "10_duplicates_and_nulls.csv": (duplicates_and_nulls, "Exact duplicate rows, repeated ids, and null-like tokens."),
    "11_mixed_formats.csv": (mixed_formats, "Dates and amounts written in several formats."),
    "12_semicolon_delimiter.csv": (other_delimiter, "Semicolon delimiter and decimal commas."),
    "13_latin1_encoding.csv": (latin1, "Latin-1 encoded, not UTF-8."),
}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", type=Path, default=Path(__file__).parent.parent / "data")
    ap.add_argument("--rows", type=int, default=20, help="data rows per file")
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()

    args.out.mkdir(parents=True, exist_ok=True)
    manifest = ["# Test data manifest", "",
                f"Generated by `tools/generate_messy_csv.py --rows {args.rows} --seed {args.seed}`.",
                "", "| File | What it tests |", "|---|---|"]
    for name, (fn, note) in FILES.items():
        rng = random.Random(f"{args.seed}:{name}")
        content = fn(rng, args.rows)
        data = content if isinstance(content, bytes) else content.encode("utf-8")
        (args.out / name).write_bytes(data)
        manifest.append(f"| `{name}` | {note} |")
    (args.out / "MANIFEST.md").write_text("\n".join(manifest) + "\n", encoding="utf-8")
    print(f"Wrote {len(FILES)} files to {args.out}")


if __name__ == "__main__":
    main()
