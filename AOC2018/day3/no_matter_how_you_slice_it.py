import argparse
import re
from dataclasses import dataclass
from pathlib import Path

PATTERN = r"^#(\d+) @ (\d+),(\d+): (\d+)x(\d+)$"


@dataclass(frozen=True)
class Rectangle:
    id: int
    from_left: int
    from_top: int
    width: int
    height: int

    @classmethod
    def parse(cls, line):
        return cls(*[int(x) for x in re.match(PATTERN, line).groups()])

    def apply(self, board: dict[tuple[int, int], int]) -> int:
        count = 0
        for row in range(1, self.height + 1):
            for col in range(1, self.width + 1):
                slot = (self.from_top + 1 + row, self.from_left + 1 + col)
                if slot not in board:
                    board[slot] = 0
                board[slot] += 1
                count += board[slot] == 2
        return count

    def size(self):
        return self.height * self.width


def find_lone_rectangle(rectangles):
    board = {}

    for rectangle in rectangles:
        rectangle.apply(board)

    for rectangle in rectangles:
        if rectangle.apply(board) == rectangle.size():
            return rectangle.id
    raise ValueError


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    args = parser.parse_args()

    board = {}
    rectangles = [Rectangle.parse(line) for line in args.input.read_text().splitlines()]
    duplicated_count = sum(rectangle.apply(board) for rectangle in rectangles)
    print(f"The duplicated count is {duplicated_count}")

    lone_id = find_lone_rectangle(rectangles)
    print(f"The lone rectangle has id {lone_id}")


if __name__ == "__main__":
    main()
