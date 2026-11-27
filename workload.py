"""
workload.py - Mission 3, Option 1: Does workload affect performance?

Runs the same CPU-bound task at several workload sizes, repeats each run,
and records the execution time. Results are printed as a table and saved
to results.csv so they can be pasted into the report.

Task: sum of squares 0^2 + 1^2 + ... + (n-1)^2 using a plain Python loop.
This is linear work: doubling n should roughly double the time.

Usage (from a terminal in this folder):
    python workload.py                      # default sizes and 5 repeats
    python workload.py --sizes 100000 1000000 10000000 --repeats 5
    python workload.py --task sort          # sort n random numbers instead
"""

import argparse
import csv
import os
import platform
import random
import statistics
import sys
import time


def sum_of_squares(n):
    """Linear work: one multiplication and one addition per step."""
    total = 0
    for i in range(n):
        total += i * i
    return total


def sort_numbers(n):
    """n log n work: sort a list of n random numbers (fixed seed)."""
    rng = random.Random(42)
    data = [rng.random() for _ in range(n)]
    start = time.perf_counter()
    data.sort()
    return time.perf_counter() - start  # time the sort only, not the list creation


def time_once(task, n):
    """Return the elapsed time in seconds for one run of the task."""
    if task == "sort":
        return sort_numbers(n)
    start = time.perf_counter()
    sum_of_squares(n)
    return time.perf_counter() - start


def main():
    parser = argparse.ArgumentParser(description="Measure how execution time changes with workload size.")
    parser.add_argument("--sizes", type=int, nargs="+", default=[100_000, 1_000_000, 10_000_000],
                        help="workload sizes to test (default: 100000 1000000 10000000)")
    parser.add_argument("--repeats", type=int, default=5, help="runs per size (default: 5)")
    parser.add_argument("--task", choices=["loop", "sort"], default="loop",
                        help="loop = sum of squares (linear), sort = sort random numbers (n log n)")
    parser.add_argument("--out", default="results.csv", help="CSV file for results")
    args = parser.parse_args()

    # Record where the code ran, so the report can state the environment.
    print("Environment")
    print(f"  Python     : {platform.python_version()} ({sys.executable})")
    print(f"  OS         : {platform.system()} {platform.release()} ({platform.machine()})")
    print(f"  Processor  : {platform.processor() or 'not reported'}")
    print(f"  Logical CPUs reported by OS: {os.cpu_count()}")
    print(f"  Task: {args.task}, repeats per size: {args.repeats}")
    print()

    time_once(args.task, 1000)  # warm-up run, not recorded

    rows = []
    first_median = None
    first_size = None
    header = f"{'Size (n)':>12} | {'Min (s)':>9} | {'Median (s)':>10} | {'Mean (s)':>9} | {'Max (s)':>9} | {'x size':>7} | {'x time':>7}"
    print(header)
    print("-" * len(header))

    for n in args.sizes:
        times = [time_once(args.task, n) for _ in range(args.repeats)]
        med = statistics.median(times)
        if first_median is None:
            first_median, first_size = med, n
        size_ratio = n / first_size
        time_ratio = med / first_median
        row = {
            "task": args.task,
            "size": n,
            "repeats": args.repeats,
            "min_s": round(min(times), 6),
            "median_s": round(med, 6),
            "mean_s": round(statistics.mean(times), 6),
            "max_s": round(max(times), 6),
            "size_ratio": round(size_ratio, 2),
            "time_ratio": round(time_ratio, 2),
            "all_runs_s": " ".join(f"{t:.6f}" for t in times),
        }
        rows.append(row)
        print(f"{n:>12,} | {row['min_s']:>9.4f} | {row['median_s']:>10.4f} | {row['mean_s']:>9.4f} | "
              f"{row['max_s']:>9.4f} | {size_ratio:>7.1f} | {time_ratio:>7.1f}")

    with open(args.out, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print()
    print(f"Saved {len(rows)} rows to {args.out}")
    print("'x size' and 'x time' compare each size with the smallest one.")
    print("If x time is close to x size, time grows linearly with workload.")


if __name__ == "__main__":
    main()
