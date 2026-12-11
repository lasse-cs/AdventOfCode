import argparse
from dataclasses import dataclass
from functools import reduce
from pathlib import Path


@dataclass(frozen=True)
class Interval:
    start: int
    end: int

    def __contains__(self, value: int) -> bool:
        return self.start <= value <= self.end

    def __len__(self):
        return self.end - self.start + 1

    def __lt__(self, other: "Interval") -> bool:
        return self.start < other.start

    def can_merge(self, other: "Interval") -> bool:
        earlier, later = self, other
        if other < self:
            earlier, later = other, self
        return later.start <= earlier.end + 1

    def merge(self, other: "Interval") -> "Interval":
        return Interval(min(self.start, other.start), max(self.end, other.end))


class Instruction:
    def __init__(self, operation, amount, conditional=None):
        self.operation = operation
        self.amount = amount
        self.conditional = conditional

    def execute(self, acc):
        if self.conditional:
            comparator, amount = self.conditional
            if comparator == ">" and not acc > amount:
                return acc
            if comparator == "<" and not acc < amount:
                return acc
        if self.operation == "+":
            return acc + self.amount
        else:
            return self.amount - acc

    def unexecute(self, interval: Interval) -> list[Interval]:
        if self.conditional is None:
            if self.operation == "+":
                return [
                    Interval(interval.start - self.amount, interval.end - self.amount)
                ]
            if self.operation == "-":
                return [
                    Interval(self.amount - interval.end, self.amount - interval.start)
                ]

        condition, amount = self.conditional
        result = []
        unchanged = Interval(interval.start, interval.end)
        # Retain only the bit that doesn't meet the conditional!
        if condition == "<" and unchanged.end >= amount:
            result.append(Interval(max(unchanged.start, amount), unchanged.end))
        if condition == ">" and unchanged.start <= amount:
            result.append(Interval(unchanged.start, min(unchanged.end, amount)))

        # Then there is also the changed part
        if self.operation == "+":
            changed = Interval(interval.start - self.amount, interval.end - self.amount)
        else:
            changed = Interval(self.amount - interval.end, self.amount - interval.start)
        # Retain only the bits that DO meet the conditional
        if condition == "<" and changed.start < amount:
            result.append(Interval(changed.start, min(changed.end, amount - 1)))
        if condition == ">" and changed.end > amount:
            result.append(Interval(max(changed.start, amount + 1), changed.end))
        return result

    @classmethod
    def parse(cls, input: str) -> "Instruction":
        parts = input.split(" ")
        kwargs = {}
        kwargs["operation"] = parts[3]
        if kwargs["operation"] == "+":
            kwargs["amount"] = int(parts[4])
        else:
            kwargs["amount"] = int(parts[2])

        if len(parts) > 5:
            kwargs["conditional"] = (parts[-2], int(parts[-1]))
        return cls(**kwargs)


def get_starting_point_intervals(instructions):
    intervals = [Interval(2026, 2026)]
    for instruction in instructions[::-1]:
        next_intervals = []
        for interval in intervals:
            next_intervals.extend(instruction.unexecute(interval))
        next_intervals.sort()
        current_idx = 0
        for i in range(len(next_intervals) - 1):
            check = next_intervals[i + 1]
            if check.can_merge(next_intervals[current_idx]):
                next_intervals[current_idx] = check.merge(next_intervals[current_idx])
                next_intervals[i + 1] = None
            else:
                current_idx = i + 1
        intervals = [i for i in next_intervals if i is not None]
    return intervals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)

    args = parser.parse_args()

    instructions = [Instruction.parse(l) for l in args.input.read_text().splitlines()]
    result = reduce(lambda x, y: y.execute(x), instructions, 2026)
    print(result)
    possible = sum(len(i) for i in get_starting_point_intervals(instructions))
    print(f"The number of options is {possible}")


if __name__ == "__main__":
    main()
