import argparse
from collections import Counter
from functools import reduce
from operator import mul
from pathlib import Path


def three_most_common(ids):
    return {c[0] for c in Counter(ids).most_common(3)}


def three_least_common(ids):
    return {c[0] for c in Counter(ids).most_common()[-3:]}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("file", type=Path)

    args = parser.parse_args()
    text = args.file.read_text()
    ids = [int(line) for line in text.splitlines()]
    common = three_most_common(ids)
    print(f"The three most common ids multiplied: {reduce(mul, common, 1)}")
    least_common = three_least_common(ids)
    print(f"The three least common ids multiplied: {reduce(mul, least_common, 1)}")


if __name__ == "__main__":
    main()
