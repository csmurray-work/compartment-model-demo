"""Build the transfer component of thesis Eq. 3.2 without imputing E or D."""
from pathlib import Path
from decimal import Decimal
import csv

NAMES = ("Brain", "CSF", "Blood", "Peripheral tissues")


def matrix(condition):
    if condition not in ("physiological", "high_rate"):
        raise ValueError("Unknown condition")
    with Path(__file__).with_name("rates.csv").open(newline="") as stream:
        rows = list(csv.DictReader(stream))
    required = {"a12", "a13", "a21", "a23", "a31", "a32", "a34", "a43"}
    if len(rows) != 8 or {r["parameter"] for r in rows} != required:
        raise ValueError("Missing, unexpected or repeated transfer")
    result = [[Decimal(0) for _ in NAMES] for _ in NAMES]
    for row in rows:
        _, a, b = row["parameter"]
        i, j = int(a) - 1, int(b) - 1
        rate = Decimal(row[condition])
        if not rate.is_finite() or rate < 0:
            raise ValueError("Invalid transfer rate")
        result[j][i] += rate
        result[i][i] -= rate
    if any(sum(col) != 0 for col in zip(*result)):
        raise ArithmeticError("Internal transfers do not balance")
    return result


if __name__ == "__main__":
    for scenario in ("physiological", "high_rate"):
        print(scenario)
        for label, row in zip(NAMES, matrix(scenario)):
            print(label, *row)
