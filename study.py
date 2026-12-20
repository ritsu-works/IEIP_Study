"""Run one or more review examples, optionally predicting the output first."""

import argparse
import os
from contextlib import closing
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile

EXAMPLES = Path(__file__).resolve().parent / "examples"
CASES = {
    8: ("08_pointer.c", "20"),
    9: ("09_distinct.sql", "200, 3, 1"),
    11: ("11_list_slicing.py", "9A7A5A3A1A"),
    12: ("12_shallow_copy.py", "10"),
    13: ("13_join.sql", "2"),
    14: ("14_string_slicing.py", "veDamuH"),
}


def fixture(number):
    return (EXAMPLES / "fixtures" / f"{number:02}.sql").read_text(encoding="utf-8")


def sql_results(db, source):
    """Keep SELECT results separate, even when a query spans several lines."""
    statement = ""
    for line in source.splitlines(keepends=True):
        statement += line
        if sqlite3.complete_statement(statement):
            yield db.execute(statement).fetchall()
            statement = ""
    if statement.strip():
        raise ValueError("Unterminated query")


def run_sql(number, source):
    with closing(sqlite3.connect(":memory:")) as db:
        db.executescript(fixture(number))
        results = list(sql_results(db, source))
    if number == 9:
        all_rows, departments, aggregate = results
        return f"{len(all_rows)}, {len(departments)}, {aggregate[0][0]}"
    (aggregate,) = results
    return str(aggregate[0][0])


def execute(number):
    path = EXAMPLES / CASES[number][0]
    if path.suffix == ".sql":
        return run_sql(number, path.read_text(encoding="utf-8"))
    if path.suffix == ".py":
        return subprocess.check_output([sys.executable, str(path)], text=True).rstrip("\n")

    with tempfile.TemporaryDirectory() as tmp:
        program = Path(tmp) / ("pointer.exe" if os.name == "nt" else "pointer")
        compiler = os.environ.get("CC", "gcc" if os.name == "nt" else "cc")
        flags = ["-std=c17", "-Wall", "-Wextra", "-Werror", "-pedantic"]
        subprocess.run([compiler, *flags, str(path), "-o", str(program)], check=True)
        return subprocess.check_output([str(program)], text=True).rstrip("\n")


def ask(number):
    if number in (9, 13):
        print(fixture(number))
    print((EXAMPLES / CASES[number][0]).read_text(encoding="utf-8"))
    if number == 9:
        print("Q1, Q2: row counts / Q3: COUNT value")
    return input("Output? ").strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quiz", action="store_true", help="predict each result before running")
    parser.add_argument("numbers", nargs="*", type=int, help="8 9 11 12 13 14 (default: all)")
    args = parser.parse_args()
    numbers = args.numbers or list(CASES)
    if any(n not in CASES for n in numbers):
        parser.error("choose from 8, 9, 11, 12, 13, 14")

    correct = 0
    for n in numbers:
        name, expected = CASES[n]
        print(f"[{n:02}] {name}")
        try:
            answer = ask(n) if args.quiz else None
            actual = execute(n)
        except (OSError, subprocess.CalledProcessError, sqlite3.Error, ValueError, EOFError) as error:
            parser.exit(1, f"{name}: {error}\n")
        if actual != expected:
            parser.exit(1, f"Expected {expected!r}, got {actual!r}\n")
        if args.quiz:
            if n == 9:
                answer = ", ".join(part.strip() for part in answer.split(","))
            match = answer == actual
            correct += int(match)
            print("Correct" if match else "Review", end=" | ")
        print(actual)
    if args.quiz:
        print(f"Score: {correct}/{len(numbers)}")


if __name__ == "__main__":
    main()
