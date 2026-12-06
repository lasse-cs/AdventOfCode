import argparse
import math
from collections import defaultdict
from pathlib import Path


def parse_line(adjacencies, line):
    frm, tos = line.strip().split("-")
    frm = int(frm)
    tos = [int(to) for to in tos.split(",")]
    for to in tos:
        adjacencies[frm].add(to)
        adjacencies[to].add(frm)


def get_adjacencies(lines):
    adjacencies = defaultdict(set)
    for line in lines:
        parse_line(adjacencies, line)
    return adjacencies


def _get_corner(adjacencies):
    for item, neighbours in adjacencies.items():
        if len(neighbours) == 2:
            return item
    raise ValueError("Unexpected input, no corner found")


def _get_next_edge(adjacencies, current, previous):
    for neighbour in adjacencies[current]:
        if neighbour == previous:
            continue
        if len(adjacencies[neighbour]) <= 3:
            return neighbour
    raise ValueError("Unexpected input, no next edge found")


def _get_common_neighbour(adjacencies, left, top, topleft):
    candidates = adjacencies[left] & adjacencies[top]
    for common in candidates:
        if common == topleft:
            continue
        return common
    raise ValueError("Unexpected input, no unseen common neighbour found")


def _get_grid(adjacencies):
    size = math.isqrt(len(adjacencies))
    grid = [[-1] * (size) for _ in range(size)]
    corner = _get_corner(adjacencies)
    grid[0][0] = corner
    # Populate the left and the down
    left, down = adjacencies[corner]
    grid[0][1] = left
    grid[1][0] = down
    for i in range(2, size):
        grid[0][i] = _get_next_edge(adjacencies, grid[0][i - 1], grid[0][i - 2])
        grid[i][0] = _get_next_edge(adjacencies, grid[i - 1][0], grid[i - 2][0])

    for row in range(1, size):
        for col in range(1, size):
            grid[row][col] = _get_common_neighbour(
                adjacencies,
                grid[row][col - 1],
                grid[row - 1][col],
                grid[row - 1][col - 1],
            )
    return grid


def find_middle_element(adjacencies):
    size = math.isqrt(len(adjacencies))
    if size == 1:
        return next(adjacencies)
    grid = _get_grid(adjacencies)
    return grid[size // 2][size // 2]


def _find(grid, item):
    for ridx, row in enumerate(grid):
        for cidx, candidate in enumerate(row):
            if candidate == item:
                return ridx, cidx
    raise ValueError(f"Grid does not contain {item}")


def find_2026_coordinates(adjacencies):
    # We are looking to find an affine map
    # f(x) = Ax + b
    # We know that
    #  f(x_1) = (47, 30)^T
    #  f(x_2) = (29, 59)^T
    #  f(x_3) = (56, 35)^T
    # Forming a matrix D with columns d_1 = x_1 - x_2 and d_2 = x_1 - x_3
    # Applying A to D eliminates b
    # AD = ((18, -9), (-29, -5)) = R
    # So A = RD^-1
    # Then b = f(x_1) - Ax_1
    # Then calculate f(x_2026)

    grid = _get_grid(adjacencies)
    x_1 = _find(grid, 1)
    x_2 = _find(grid, 2)
    x_3 = _find(grid, 3)
    d_1 = (x_1[0] - x_2[0], x_1[1] - x_2[1])
    d_2 = (x_1[0] - x_3[0], x_1[1] - x_3[1])
    det = d_1[0] * d_2[1] - d_1[1] * d_2[0]
    a = [
        [(18 * d_2[1] + 9 * d_1[1]) / det, (-18 * d_2[0] - 9 * d_1[0]) / det],
        [(-29 * d_2[1] + 5 * d_1[1]) / det, (29 * d_2[0] - 5 * d_1[0]) / det],
    ]
    b = [
        47 - a[0][0] * x_1[0] - a[0][1] * x_1[1],
        30 - a[1][0] * x_1[0] - a[1][1] * x_1[1],
    ]

    x_2026 = _find(grid, 2026)
    return [
        a[0][0] * x_2026[0] + a[0][1] * x_2026[1] + b[0],
        a[1][0] * x_2026[0] + a[1][1] * x_2026[1] + b[1],
    ]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)

    args = parser.parse_args()
    lines = args.input.read_text().strip().splitlines()
    adjacencies = get_adjacencies(lines)
    middle = find_middle_element(adjacencies)
    print(f"The middle element is {middle}")
    row, col = find_2026_coordinates(adjacencies)
    print(f"The element 2026 is at coordinats {row}, {col}")


if __name__ == "__main__":
    main()
