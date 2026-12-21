import argparse
import re
from collections import defaultdict
from pathlib import Path


PATTERN = r"Guard #(\d+)"


def get_ledger(lines):
    def empty_record():
        return {"total": 0, "minutes": defaultdict(int)}

    ledger = defaultdict(empty_record)
    guard = None
    it = iter(lines)
    for line in it:
        if match := re.search(PATTERN, line):
            guard = int(match.group(1))
        if "asleep" in line:
            sleep_minute = int(line[15:17])
            wake_line = next(it)
            wake_minute = int(wake_line[15:17])
            for minute in range(sleep_minute, wake_minute):
                ledger[guard]["total"] += 1
                ledger[guard]["minutes"][minute] += 1
    return ledger


def first_strategy(ledger):
    most_sleeps = max(ledger, key=lambda x: ledger[x]["total"])
    sleepiest_minute = max(
        ledger[most_sleeps]["minutes"], key=lambda x: ledger[most_sleeps]["minutes"][x]
    )
    return most_sleeps, sleepiest_minute


def second_strategy(ledger):
    most_guard = None
    most_times = 0
    most_minute = 0
    for guard, record in ledger.items():
        minute = max(record["minutes"], key=lambda x: record["minutes"][x])
        times = record["minutes"][minute]
        if times > most_times:
            most_guard = guard
            most_times = times
            most_minute = minute
    return most_guard, most_minute


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    args = parser.parse_args()

    lines = args.input.read_text().splitlines()
    lines.sort()
    ledger = get_ledger(lines)
    guard, minute = first_strategy(ledger)
    print(f"Sleepiest guard x Sleepiest minute: {guard * minute}")

    guard, minute = second_strategy(ledger)
    print(f"Frequent sleeper guard x frequent sleep minute: {guard * minute}")


if __name__ == "__main__":
    main()
