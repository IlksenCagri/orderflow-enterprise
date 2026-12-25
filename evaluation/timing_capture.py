"""Anonymous paired timing recorder for the portfolio evaluation (stdlib only)."""
import argparse
import csv
import math
from pathlib import Path
import time
import uuid

FIELDS = ("pair_id", "task", "method", "elapsed_seconds", "source")
TASKS = ("preparation", "retrieval")
METHODS = ("manual", "portal")
DEFAULT_LOG = Path.home() / ".orderflow" / "timings.csv"

def validate(pair_id, task, method, seconds, source):
    # Canonical v4 random UUIDs; no names, customer data, free text or timestamps.
    value = uuid.UUID(pair_id)
    if value.version != 4 or str(value) != pair_id:
        raise ValueError("Use a random pair ID from new-pair.")
    if task not in TASKS or method not in METHODS or source not in ("stopwatch", "observed"):
        raise ValueError("Unknown task, method or source.")
    n = float(seconds)
    if not math.isfinite(n) or not .001 <= n <= 86400:
        raise ValueError("Elapsed seconds must be between 0.001 and 86400.")
    return dict(zip(FIELDS, (pair_id, task, method, f"{n:.3f}", source)))

def read_rows(path):
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != list(FIELDS):
            raise ValueError("Invalid timing-log schema.")
        rows = []
        seen = set()
        for row in reader:
            if set(row) != set(FIELDS) or any(v is None for v in row.values()):
                raise ValueError("Invalid timing-log row.")
            item = validate(*(row[k] for k in FIELDS))
            key = tuple(item[k] for k in FIELDS[:3])
            if key in seen:
                raise ValueError("Duplicate paired observation.")
            seen.add(key)
            rows.append(item)
        return rows

def record(path, pair_id, task, method, seconds, source):
    row = validate(pair_id, task, method, seconds, source)
    path.parent.mkdir(parents=True, exist_ok=True)
    prior = read_rows(path)
    key = tuple(row[k] for k in FIELDS[:3])
    if any(tuple(r[k] for k in FIELDS[:3]) == key for r in prior):
        raise ValueError("This pair/task/method is already recorded; use a new pair.")
    with path.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if not prior and f.tell() == 0:
            writer.writeheader()
        writer.writerow(row)
    return row

def export(log, output):
    rows = read_rows(log)
    if output.resolve() == log.resolve():
        raise ValueError("Choose a separate export path.")
    output.parent.mkdir(parents=True, exist_ok=True)
    # Do not overwrite an existing deliverable.
    with output.open("x", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--log", type=Path, default=DEFAULT_LOG)
    commands = parser.add_subparsers(dest="cmd", required=True)
    commands.add_parser("new-pair")
    for name in ("capture", "record"):
        sub = commands.add_parser(name)
        sub.add_argument("--pair", required=True)
        sub.add_argument("--task", choices=TASKS, required=True)
        sub.add_argument("--method", choices=METHODS, required=True)
        if name == "record":
            sub.add_argument("--seconds", type=float, required=True)
    e = commands.add_parser("export")
    e.add_argument("--output", type=Path, required=True)
    a = parser.parse_args(argv)
    if a.cmd == "new-pair":
        print(uuid.uuid4())
        return
    try:
        if a.cmd == "export":
            print(f"Exported {export(a.log, a.output)} observations.")
            return
        if a.cmd == "capture":
            validate(a.pair, a.task, a.method, 1, "stopwatch")
            input("Press Enter at task start.")
            start = time.perf_counter()
            input("Press Enter when the task is complete.")
            seconds, source = max(.001, time.perf_counter() - start), "stopwatch"
        else:
            seconds, source = a.seconds, "observed"
        print(record(a.log, a.pair, a.task, a.method, seconds, source))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))

if __name__ == "__main__":
    main()
