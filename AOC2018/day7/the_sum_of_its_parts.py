import argparse
import graphlib
import re
import sched
from collections import defaultdict
from heapq import heappop, heappush
from pathlib import Path

PATTERN = r"^Step (\w+) must be finished before step (\w+) can begin\.$"


def task_duration(letter, base):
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

    graph = defaultdict(set)
    for line in args.input.read_text().splitlines():
        needed, enable = re.match(PATTERN, line).groups()
        graph[enable].add(needed)

    order = ""
    sorter = graphlib.TopologicalSorter(graph)
    sorter.prepare()
    awaiting = []
    while awaiting or sorter.is_active():
        for ready in sorter.get_ready():
            heappush(awaiting, ready)
        item = heappop(awaiting)
        order += item
        sorter.done(item)
    print(f"The order of tasks is {order}")

    workers = args.workers
    delay = args.delay
    timer = Timer()
    sorter = graphlib.TopologicalSorter(graph)
    sorter.prepare()
    awaiting = []

    scheduler = sched.scheduler(timer.now, timer.sleep)

    def schedule_tasks():
        nonlocal workers
        for ready in sorter.get_ready():
            heappush(awaiting, ready)

        while workers and awaiting:
            workers -= 1
            task = heappop(awaiting)
            duration = task_duration(task, delay)
            scheduler.enter(
                duration, priority=0, action=complete_task, argument=(task,)
            )

    def complete_task(task):
        nonlocal workers
        workers += 1
        sorter.done(task)
        scheduler.enter(0, priority=1, action=schedule_tasks)

    schedule_tasks()
    scheduler.run()
    print(f"All work is completed after {timer.now()} seconds.")


if __name__ == "__main__":
    main()
