import argparse
import itertools
from collections import Counter
from pathlib import Path


def count_duplicates_and_triples(box_ids):
    duplicates = 0
    triples = 0
    for box_id in box_ids:
        counter = Counter(box_id)
        duplicates += any(count == 2 for count in counter.values())
        triples += any(count == 3 for count in counter.values())
    return duplicates, triples


def find_correct_box_common_letters(box_ids):
    for first, second in itertools.combinations(box_ids, 2):
        skip = None
        for i in range(len(first)):
            if first[i] == second[i]:
                continue
            elif skip is None:
                skip = i
            else:
                break
        else:
            return first[:skip] + first[skip + 1 :]
    raise ValueError


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    args = parser.parse_args()

    box_ids = args.input.read_text().splitlines()
    duplicates, triples = count_duplicates_and_triples(box_ids)
    print(f"The checksum is {duplicates * triples}")

    correct_common_letters = find_correct_box_common_letters(box_ids)
    print(f"The correct boxes have common letters {correct_common_letters}")


if __name__ == "__main__":
    main()
