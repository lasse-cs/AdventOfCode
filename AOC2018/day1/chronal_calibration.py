import argparse
from pathlib import Path


def get_repeated_frequency(numbers):
    seen = {0}
    running = 0
    while True:
        for number in numbers:
            running += number
            if running in seen:
                return running
            seen.add(running)
    raise ValueError


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)

    args = parser.parse_args()

    numbers = [int(x) for x in args.input.read_text().splitlines()]
    result = sum(numbers)
    print(f"The frequency is {result}")
    repeated = get_repeated_frequency(numbers)
    print(f"The first repeated frequency is {repeated}")


if __name__ == "__main__":
    main()
