"""Check the published timing table against the retained nanosecond samples."""

import csv
import re
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def verify(directory):
    values = defaultdict(list)
    with (directory / "samples.csv").open(encoding="utf-8", newline="") as source:
        rows = csv.reader(source)
        if next(rows) != ["project", "elapsed_ns"]:
            raise ValueError("Unexpected CSV header")
        for project, elapsed in rows:
            if not elapsed.isdecimal():
                raise ValueError(f"Invalid duration for {project}")
            values[project].append(int(elapsed))

    checked = set()
    for line in (directory / "README.md").read_text(encoding="utf-8").splitlines():
        match = re.match(r"^\| \[([\w-]+)\]", line)
        if not match or match[1] == "orderbookx":
            continue
        name = match[1]
        samples = sorted(values[name])
        _, _, count, *reported = line.strip("| ").split(" | ")
        if name in checked or not samples or len(samples) != int(count):
            raise ValueError(f"Duplicate project or incorrect sample count for {name}")
        computed = [
            Decimal(samples[(len(samples) * p - 1) // 100]) / 1_000_000
            for p in (50, 95, 99)
        ]
        if computed != list(map(Decimal, reported)):
            raise ValueError(f"Percentile mismatch for {name}")
        checked.add(name)

    total = sum(map(len, values.values()))
    if checked != set(values) or len(checked) != 15 or total != 5000:
        raise ValueError("Expected 15 workloads and 5,000 samples")
    print(f"Verified {3 * len(checked)} percentiles from {total:,} samples.")


if __name__ == "__main__":
    verify(ROOT)
