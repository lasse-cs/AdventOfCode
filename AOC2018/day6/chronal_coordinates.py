import argparse
from collections import defaultdict, deque
from pathlib import Path

DIRECTIONS = ((1, 0), (0, 1), (-1, 0), (0, -1))


def distance_sum(point, coordinates):
    total = 0
    for coordinate in coordinates:
        total += abs(point[0] - coordinate[0]) + abs(point[1] - coordinate[1])
    return total


def find_max_size_finite_region(coordinates):
    right = max(c[0] for c in coordinates)
    left = min(c[0] for c in coordinates)
    top = min(c[1] for c in coordinates)
    bottom = max(c[1] for c in coordinates)

    frontier = deque()
    for i, c in enumerate(coordinates):
        frontier.append(((c[0] - left, c[1] - top), i))
    right -= left
    bottom -= top

    grid = []
    for _ in range(bottom + 1):
        row = ["X"] * (right + 1)
        grid.append(row)

    area_sizes = defaultdict(int)
    on_boundary = set()
    while frontier:
        level_size = len(frontier)
        next_fill = {}
        for _ in range(level_size):
            coordinate, label = frontier.popleft()
            if grid[coordinate[1]][coordinate[0]] != "X":
                continue
            if coordinate[0] == 0 or coordinate[0] == right:
                on_boundary.add(label)
            if coordinate[1] == 0 or coordinate[1] == bottom:
                on_boundary.add(label)
            grid[coordinate[1]][coordinate[0]] = label
            area_sizes[label] += 1
            if label == ".":
                continue
            for d in DIRECTIONS:
                next_coordinate = (coordinate[0] + d[0], coordinate[1] + d[1])
                if next_coordinate[0] < 0 or next_coordinate[0] > right:
                    continue
                if next_coordinate[1] < 0 or next_coordinate[1] > bottom:
                    continue
                if grid[next_coordinate[1]][next_coordinate[0]] != "X":
                    continue
                if next_coordinate in next_fill and next_fill[next_coordinate] != label:
                    next_fill[next_coordinate] = "."
                else:
                    next_fill[next_coordinate] = label
        for coordinate, label in next_fill.items():
            frontier.append((coordinate, label))

    return max(size for label, size in area_sizes.items() if label not in on_boundary)


def find_close_area_size(coordinates, threshold):
    frontier = deque(coordinates)
    explored = set(coordinates)
    size = 0
    while frontier:
        level_size = len(frontier)
        for _ in range(level_size):
            coordinate = frontier.popleft()
            amount = distance_sum(coordinate, coordinates)
            if amount >= threshold:
                continue
            size += 1
            for direction in DIRECTIONS:
                next_coordinate = (
                    coordinate[0] + direction[0],
                    coordinate[1] + direction[1],
                )
                if next_coordinate in explored:
                    continue
                explored.add(next_coordinate)
                frontier.append(next_coordinate)
    return size


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--threshold", type=int, default=10_000)
    args = parser.parse_args()

    coordinates = []
    for line in args.input.read_text().splitlines():
        a, b = line.split(", ")
        coordinates.append((int(a), int(b)))

    max_size = find_max_size_finite_region(coordinates)
    print(f"The maximum area size is {max_size}")

    size = find_close_area_size(coordinates, args.threshold)
    print(f"The area within the threshold distance of all points is size {size}")


if __name__ == "__main__":
    main()
