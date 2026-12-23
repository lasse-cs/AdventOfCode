import argparse
from pathlib import Path


def build_grid(serial):
    grid = []
    for y in range(1, 301):
        row = []
        for x in range(1, 301):
            rack_id = x + 10
            power_level = (((((rack_id * y) + serial) * rack_id) // 100) % 10) - 5
            row.append(power_level)
        grid.append(row)
    return grid


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("serial", type=int)
    args = parser.parse_args()

    grid = build_grid(args.serial)
    max_power = -100
    top_left = None
    for x in range(1, 299):
        for y in range(1, 299):
            power = sum(grid[y + i - 1][x + j - 1] for i in range(3) for j in range(3))
            if power > max_power:
                max_power = power
                top_left = (x, y)
    print(f"The max 3x3 power is {max_power} at {top_left}")

    max_size = 1
    for size in range(1, 301):
        print(size)
        for x in range(1, 302 - size):
            for y in range(1, 302 - size):
                power = sum(
                    grid[y + i - 1][x + j - 1] for i in range(size) for j in range(size)
                )
                if power > max_power:
                    max_power = power
                    top_left = (x, y)
                    max_size = size
    print(
        f"The maximum power is {max_power} at {top_left} with size {max_size}x{max_size}"
    )


if __name__ == "__main__":
    main()
