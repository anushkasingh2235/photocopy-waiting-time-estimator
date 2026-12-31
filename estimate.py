"""Estimate queue delays using historical job durations."""
import argparse
import csv
import heapq
import statistics
from datetime import datetime, timedelta
from pathlib import Path

TYPES = ("print", "photocopy", "bind")
FIELDS = ("job_id", "job_type", "pages", "start_time", "end_time")


def load_jobs(path):
    jobs, seen = [], set()
    with open(path, newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames != list(FIELDS):
            raise ValueError("Expected columns: " + ",".join(FIELDS))
        for line, row in enumerate(reader, 2):
            try:
                if None in row or any(not row[k] for k in FIELDS):
                    raise ValueError("missing or extra fields")
                ident = row["job_id"].strip()
                kind = row["job_type"].strip().lower()
                pages = int(row["pages"])
                start = datetime.fromisoformat(row["start_time"])
                end = datetime.fromisoformat(row["end_time"])
                seconds = (end - start).total_seconds()
                if not ident or ident in seen or kind not in TYPES or pages <= 0 or seconds <= 0:
                    raise ValueError("invalid ID, type, pages or duration")
                seen.add(ident)
                jobs.append((kind, pages, seconds))
            except (ValueError, TypeError) as exc:
                raise ValueError(f"Row {line}: {exc}") from exc
    if not jobs:
        raise ValueError("No observations. Supply real data or select the hypothetical dataset.")
    return jobs


def parse_queue(items):
    queue = []
    for item in items:
        try:
            kind, count = item.split(":")
            pages = int(count)
            if kind not in TYPES or pages <= 0:
                raise ValueError
        except ValueError as exc:
            raise ValueError(f"Invalid queue item {item!r}; use print:20, photocopy:10 or bind:30") from exc
        queue.append((kind, pages))
    return queue


def duration(jobs, kind, pages):
    # Median seconds per page for all three job types.
    rates = [seconds / count for typ, count, seconds in jobs if typ == kind]
    if not rates:
        raise ValueError(f"No observations for {kind}")
    return statistics.median(rates) * pages


def estimate(jobs, queue, target, stations=1, busy=()):
    if stations < 1 or len(busy) > stations or any(s < 0 for s in busy):
        raise ValueError("Stations must be positive and busy minutes must fit the station count")
    # Each station is an interchangeable worker and equipment set.
    available = [m * 60 for m in busy] + [0.0] * (stations - len(busy))
    heapq.heapify(available)
    for kind, pages in queue:
        free_at = heapq.heappop(available)
        heapq.heappush(available, free_at + duration(jobs, kind, pages))
    wait = heapq.heappop(available)
    processing = duration(jobs, *target)
    return wait, processing


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path(__file__).with_name("data.csv"))
    parser.add_argument("--job", nargs="+", required=True, help="One target job, e.g. print:20")
    parser.add_argument("--queue", nargs="*", default=[], help="Jobs ahead in arrival order")
    parser.add_argument("--stations", type=int, default=1, help="Interchangeable service stations")
    parser.add_argument("--busy-minutes", nargs="*", type=float, default=[],
                        help="Remaining minutes on occupied stations, e.g. 4 7")
    args = parser.parse_args()
    try:
        import math
        if any(not math.isfinite(m) for m in args.busy_minutes):
            raise ValueError("Busy minutes must be finite")
        jobs = load_jobs(args.data)
        target = parse_queue(args.job)
        if len(target) != 1:
            raise ValueError("Provide exactly one target job")
        wait, processing = estimate(jobs, parse_queue(args.queue), target[0],
                                    args.stations, args.busy_minutes)
    except (OSError, ValueError) as exc:
        parser.exit(2, f"Error: {exc}\n")
    finish = datetime.now() + timedelta(seconds=wait + processing)
    print(f"Estimated queue wait: {wait / 60:.1f} minutes")
    print(f"Estimated processing: {processing / 60:.1f} minutes")
    print(f"Estimated time until completion: {(wait + processing) / 60:.1f} minutes")
    print(f"Estimated completion: {finish:%H:%M}")
    print(f"Historical observations: {len(jobs)}")


if __name__ == "__main__":
    main()
