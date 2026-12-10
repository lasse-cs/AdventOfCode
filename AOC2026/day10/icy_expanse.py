import argparse
from collections import deque
from functools import reduce
from heapq import heappop, heappush
from operator import mul
from pathlib import Path

DIRECTIONS = [(0, 1), (0, -1), (1, 0), (-1, 0)]


def get_free_neighbours(position, region):
    result = []
    row, col = position
    for direction in DIRECTIONS:
        if region[row + direction[0]][col + direction[1]] == "#":
            continue
        result.append((row + direction[0], col + direction[1]))
    return result


def score_robot(start, region):
    moves = 0
    to_explore = deque()
    to_explore.append(start)
    seen = {start}
    while to_explore:
        level_size = len(to_explore)
        for _ in range(level_size):
            item = to_explore.popleft()
            if region[item[0]][item[1]] == "S":
                return moves
            for neighbour in get_free_neighbours(item, region):
                if neighbour in seen:
                    continue
                seen.add(neighbour)
                to_explore.append(neighbour)
        moves += 1


def score_region(region):
    total = 0
    for nrow, row in enumerate(region):
        for ncol, item in enumerate(row):
            if item != "@":
                continue
            total += score_robot((nrow, ncol), region)
    return total


def get_next_positions(robots, region):
    next_positions = []
    for direction in DIRECTIONS:
        after_move = ()
        for row, col in robots:
            if region[row + direction[0]][col + direction[1]] == "#":
                after_move += ((row, col),)
            else:
                after_move += ((row + direction[0], col + direction[1]),)
        if after_move != robots:
            next_positions.append(after_move)
    return next_positions


def score_broadcast_region(region):
    robots = ()
    solutions = ()
    for nrow, row in enumerate(region):
        for ncol, item in enumerate(row):
            if item == "@":
                robots += ((nrow, ncol),)
            if item == "S":
                solutions += ((nrow, ncol),)

    # First - do a BFS backwards from the solution to get the distance to the solution
    distances = {}
    for solution in solutions:
        to_explore = deque()
        to_explore.append(solution)
        moves = 0
        while to_explore:
            level_size = len(to_explore)
            for _ in range(level_size):
                item = to_explore.popleft()
                distances[item] = moves
                for neighbour in get_free_neighbours(item, region):
                    if neighbour in distances:
                        continue
                    distances[neighbour] = 0
                    to_explore.append(neighbour)
            moves += 1

    # Do an A* search
    # The heuristic is the maximum(?) distance to the solution
    class Node:
        def __init__(self, locations, moves, heuristic):
            self.locations = locations
            self.moves = moves
            self.heuristic = heuristic

        def __lt__(self, other):
            return (self.moves + self.heuristic) < (other.moves + other.heuristic)

    def calculate_heuristic(locations):
        return max(distances[l] for l in locations)

    frontier = []
    heappush(frontier, Node(robots, 0, calculate_heuristic(robots)))
    explored = {robots: 0}

    while frontier:
        node = heappop(frontier)
        if node.locations == solutions:
            return node.moves
        for positions in get_next_positions(node.locations, region):
            if positions not in explored or explored[positions] > node.moves + 1:
                explored[positions] = node.moves + 1
                heappush(
                    frontier,
                    Node(positions, node.moves + 1, calculate_heuristic(positions)),
                )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    args = parser.parse_args()

    regions = [r.splitlines() for r in args.input.read_text().split("\n\n")]
    scores = [score_region(region) for region in regions]
    total = reduce(mul, scores, 1)
    print(f"The total scores for the regions is {total}")
    broadcast_scores = [score_broadcast_region(region) for region in regions]
    total = reduce(mul, broadcast_scores, 1)
    print(f"The total broadcast scores for the regions is {total}")


if __name__ == "__main__":
    main()
