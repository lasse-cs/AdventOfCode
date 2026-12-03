import argparse
from itertools import combinations
from pathlib import Path

TREE = "#"


def check_square(forest, top_left, row_diff, col_diff):
    row, col = top_left
    # bottom_left = (row + col_diff, col - row_diff)
    # bottom_right = (row + col_diff + row_diff, col - row_diff + col_diff)
    if row + col_diff + row_diff >= len(forest):
        return False
    if col - row_diff < 0:
        return False
    if col - row_diff + col_diff >= len(forest[row]):
        return False
    return (
        forest[row + col_diff][col - row_diff] == TREE
        and forest[row + col_diff + row_diff][col - row_diff + col_diff] == TREE
    )


def count_boxes(forest):
    result = 0
    forest = forest.splitlines()
    for ridx, row in enumerate(forest):
        candidates = []
        for cidx, position in enumerate(row):
            if position == TREE:
                candidates.append(cidx)
        for start, end in combinations(candidates, 2):
            result += check_square(forest, (ridx, start), 0, end - start)
    return result


def count_rotated_boxes(forest):
    forest = forest.splitlines()
    trees = []
    for ridx, row in enumerate(forest):
        for cidx, position in enumerate(row):
            if position == TREE:
                trees.append((ridx, cidx))

    result = 0
    for top_left, top_right in combinations(trees, 2):
        row_diff, col_diff = top_right[0] - top_left[0], top_right[1] - top_left[1]
        if row_diff < 0 or col_diff <= 0:
            continue
        result += check_square(forest, top_left, row_diff, col_diff)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    args = parser.parse_args()

    forest = args.input.read_text().strip()
    boxes = count_boxes(forest)
    print(f"The forest has {boxes} squares.")
    rotated = count_rotated_boxes(forest)
    print(f"The forest has {rotated} rotated squares.")


if __name__ == "__main__":
    main()
