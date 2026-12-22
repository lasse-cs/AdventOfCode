from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Node:
    children: list[Node] = field(default_factory=list)
    metadata: list[int] = field(default_factory=list)

    @classmethod
    def parse(cls, str):
        entries = iter(int(x) for x in str.strip().split(" "))
        return cls._parse(entries)

    @classmethod
    def _parse(cls, iterator):
        number_of_children = next(iterator)
        number_of_metadata = next(iterator)
        node = cls()
        for _ in range(number_of_children):
            node.children.append(cls._parse(iterator))
        for _ in range(number_of_metadata):
            node.metadata.append(next(iterator))
        return node

    def total_metadata(self):
        return sum(self.metadata) + sum(
            child.total_metadata() for child in self.children
        )

    def value(self):
        if not self.children:
            return sum(self.metadata)
        total = 0
        for index in self.metadata:
            try:
                total += self.children[index - 1].value()
            except IndexError:
                continue
        return total


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    args = parser.parse_args()

    tree = Node.parse(args.input.read_text())
    total_metadata = tree.total_metadata()
    print(f"The total metadata is {total_metadata}")

    root_value = tree.value()
    print(f"The value of the root node is {root_value}")


if __name__ == "__main__":
    main()
