import argparse
from pathlib import Path


def reduce(polymer, skip_letter=""):
    stack = []
    for letter in polymer:
        if letter.lower() == skip_letter:
            continue

        if not stack:
            stack.append(letter)
            continue
        top = stack[-1]
        if top != letter and top.lower() == letter.lower():
            stack.pop()
        else:
            stack.append(letter)
    return "".join(stack)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    args = parser.parse_args()

    polymer = args.input.read_text().strip()
    reduced = reduce(polymer)
    print(f"The reduced length is {len(reduced)}")

    fully_reduced = min(
        len(reduce(reduced, skip_letter=letter))
        for letter in "abcdefghijklmnopqrstuvwxyz"
    )
    print(f"The minimal reduced length with a skip is {fully_reduced}")


if __name__ == "__main__":
    main()
