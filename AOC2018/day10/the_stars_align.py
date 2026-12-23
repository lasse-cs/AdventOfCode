import argparse
import re
from pathlib import Path

PATTERN = r"^position=<(\s*-?\d+), (\s*-?\d+)> velocity=<(\s*-?\d+), (\s*-?\d+)>$"

DIRECTIONS = ((0, 1), (0, -1), (1, 0), (-1, 0))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    args = parser.parse_args()

    positions = []
    velocities = []
    for line in args.input.read_text().splitlines():
        px, py, vx, vy = re.match(PATTERN, line).groups()
        positions.append([int(px), int(py)])
        velocities.append((int(vx), int(vy)))
    for time in range(100000):
        alignment_score = calculate_alignment_score(positions)
        if alignment_score >= 1.5:
            print_positions(positions)
            print(f"The messaged appeared after time {time}")
            break
        for position, velocity in zip(positions, velocities):
            position[0] += velocity[0]
            position[1] += velocity[1]


def print_positions(positions):
    min_x = min(px for px, _ in positions)
    max_x = max(px for px, _ in positions)
    min_y = min(py for _, py in positions)
    max_y = max(py for _, py in positions)

    grid = [["."] * (max_x - min_x + 1) for _ in range(max_y - min_y + 1)]
    for px, py in positions:
        grid[py - min_y][px - min_x] = "*"

    print("\n".join("".join(row) for row in grid))


def calculate_alignment_score(positions):
    positions = {(px, py) for px, py in positions}
    score = 0
    for px, py in positions:
        for dx, dy in DIRECTIONS:
            score += (px + dx, py + dy) in positions
    return score / len(positions)


if __name__ == "__main__":
    main()
