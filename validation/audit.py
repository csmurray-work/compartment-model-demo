"""Compare a local archival solver script with Table 3.1, without executing it."""
import ast
import csv
from decimal import Decimal
from pathlib import Path
import sys


def audit(script, table):
    source = Path(script).read_text(encoding="utf-8-sig")
    tree = ast.parse(source)
    with Path(table).open(newline="") as f:
        rows = list(csv.DictReader(f))
    order = "a12 a13 a21 a23 a31 a32 a34 a43".split()
    if [r["parameter"] for r in rows] != order:
        raise ValueError("Check parameter order against Table 3.1")
    for name, condition in [("A", "physiological"), ("A1", "high_rate")]:
        vector, = [n.value for n in ast.walk(tree) if isinstance(n, ast.Assign)
                   and isinstance(n.targets[0], ast.Name) and n.targets[0].id == name]
        if not isinstance(vector, ast.List) or len(vector.elts) != len(rows):
            raise ValueError("Expected one literal rate vector with eight values")
        for row, node in zip(rows, vector.elts):
            actual = ast.get_source_segment(source, node)
            expected = row[condition]
            yield [condition, row["parameter"], expected,
                   "match" if Decimal(actual) == Decimal(expected) else "different"]


if __name__ == "__main__":
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["condition", "parameter", "thesis", "status"])
    writer.writerows(audit(*sys.argv[1:]))
