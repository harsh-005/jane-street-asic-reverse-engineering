"""Count transitions in a digital trace CSV with time in its first column."""

import argparse
import csv
from pathlib import Path


def summarize(path: Path) -> None:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        columns = reader.fieldnames or []
        if len(columns) < 2 or columns[0] != "time" or len(set(columns)) != len(columns):
            raise ValueError("Expected unique columns starting with time, followed by signals")

        signals = columns[1:]
        transitions = dict.fromkeys(signals, 0)
        rising_edges = dict.fromkeys(signals, 0)
        previous = None
        for row in reader:
            if None in row or not row["time"] or any(row[s] not in ("0", "1") for s in signals):
                raise ValueError(f"Row {reader.line_num} must have a time and one 0 or 1 per signal")

            if previous is not None:
                for signal in signals:
                    transitions[signal] += previous[signal] != row[signal]
                    rising_edges[signal] += previous[signal] == "0" and row[signal] == "1"
            previous = row

        if previous is None:
            raise ValueError("Trace has no data rows")

    for signal in signals:
        print(f"{signal}: {transitions[signal]} transitions, {rising_edges[signal]} rising edges")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    args = parser.parse_args()
    try:
        summarize(args.trace)
    except (OSError, ValueError) as error:
        parser.error(str(error))