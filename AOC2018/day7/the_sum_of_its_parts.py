import argparse
import re
import sched
from collections import defaultdict
from heapq import heappop, heappush
from pathlib import Path

PATTERN = r"^Step (\w+) must be finished before step (\w+) can begin.$"


def letter_time(letter, base):
    return base + ord(letter) - ord("A") + 1


class Timer:
    def __init__(self):
        self.time = 0

    def sleep(self, amount):
        self.time += amount

    def now(self):
        return self.time


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--delay", type=int, default=60)
    parser.add_argument("--workers", type=int, default=5)
    args = parser.parse_args()

    requirements = defaultdict(set)
    enables = defaultdict(set)

    for line in args.input.read_text().splitlines():
        match = re.match(PATTERN, line)
        needed, enable = match.groups()
        requirements[enable].add(needed)
        enables[needed].add(enable)

    order = ""
    possible = []
    for x in enables:
        if x in requirements:
            continue
        heappush(possible, x)
    while possible:
        item = heappop(possible)
        order += item
        for maybe_enabled in enables[item]:
            if requires := requirements.get(maybe_enabled):
                requires.remove(item)
                if not requires:
                    heappush(possible, maybe_enabled)
                    del requirements[maybe_enabled]
    print(order)

    workers = [i + 1 for i in range(args.workers)]
    timer = Timer()
    requirements = defaultdict(set)
    enables = defaultdict(set)

    for line in args.input.read_text().splitlines():
        match = re.match(PATTERN, line)
        needed, enable = match.groups()
        requirements[enable].add(needed)
        enables[needed].add(enable)

    possible = []
    for x in enables:
        if x in requirements:
            continue
        heappush(possible, x)
    scheduler = sched.scheduler(timer.now, timer.sleep)

    def complete_task(task, worker):
        print(f"Completing task {task} on {worker} at time {timer.now()}")
        workers.append(worker)
        for maybe_enabled in enables[task]:
            if requires := requirements.get(maybe_enabled):
                requires.remove(task)
                if not requires:
                    heappush(possible, maybe_enabled)
                    del requirements[maybe_enabled]

        # If there are more tasks that complete at the same time
        if scheduler._queue and scheduler._queue[0][0] == timer.now():
            return

        while workers and possible:
            worker = workers.pop()
            task = heappop(possible)
            duration = letter_time(task, args.delay)
            scheduler.enter(
                duration,
                priority=ord(task),
                action=complete_task,
                argument=(task, worker),
            )

    while workers and possible:
        worker = workers.pop()
        task = heappop(possible)
        duration = letter_time(task, args.delay)
        scheduler.enter(
            duration,
            priority=ord(task),
            action=complete_task,
            argument=(task, worker),
        )

    scheduler.run()
    print(timer.now())


if __name__ == "__main__":
    main()
