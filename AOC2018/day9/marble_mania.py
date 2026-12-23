from __future__ import annotations

import argparse
import re
from dataclasses import dataclass
from pathlib import Path


PATTERN = r"^(\d+) players; last marble is worth (\d+) points$"


class MarbleGame:
    @dataclass
    class Node:
        value: int
        clockwise: MarbleGame.Node | None = None
        anticlockwise: MarbleGame.Node | None = None

    def __init__(self):
        node = MarbleGame.Node(value=0)
        node.clockwise = node
        node.anticlockwise = node
        self.current = node

    def add(self, marble: int) -> int:
        score = 0

        if marble % 23 != 0:
            node = MarbleGame.Node(value=marble)
            one_clockwise = self.current.clockwise
            two_clockwise = one_clockwise.clockwise
            node.anticlockwise = one_clockwise
            node.clockwise = two_clockwise
            one_clockwise.clockwise = node
            two_clockwise.anticlockwise = node
            self.current = node
        else:
            score += marble
            node_to_remove = self.current
            for _ in range(7):
                node_to_remove = node_to_remove.anticlockwise
            score += node_to_remove.value
            before = node_to_remove.anticlockwise
            after = node_to_remove.clockwise
            before.clockwise = after
            after.anticlockwise = before
            self.current = after
        return score


def play_game(players, marbles):
    scores = {i: 0 for i in range(players)}
    game = MarbleGame()
    for marble in range(1, marbles + 1):
        scores[marble % players] += game.add(marble)
    return max(scores.values())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    args = parser.parse_args()

    for line in args.input.read_text().splitlines():
        players, marbles = [int(x) for x in re.match(PATTERN, line).groups()]
        high_score = play_game(players, marbles)
        print(f"{line}: high score is {high_score}")

        marbles *= 100
        high_score = play_game(players, marbles)
        print(
            f"{players} players; last marble is worth {marbles} points: high score is {high_score}"
        )


if __name__ == "__main__":
    main()
