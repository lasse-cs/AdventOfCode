import argparse
from pathlib import Path


def instruction_count_for_barcode(barcode):
    positions = {}
    for position, character in enumerate(barcode):
        if character == "?":
            continue
        if character not in positions:
            positions[character] = []
        positions[character].append(position)
    if not positions:
        return 1

    for length in range(len(positions), len(barcode) + 1):
        if check_length(positions, length):
            return length
    # Don't expect to get here.
    return len(barcode)


def check_length(positions, length):
    sequence = [""] * length
    for character, character_positions in positions.items():
        for position in character_positions:
            sequence_position = position % length
            if sequence[sequence_position] == "":
                sequence[sequence_position] = character
            elif sequence[sequence_position] == character:
                continue
            else:
                return False
    return True


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    args = parser.parse_args()

    barcodes = args.input.read_text().splitlines()
    total_count = sum(instruction_count_for_barcode(barcode) for barcode in barcodes)
    print(f"The total instruction count for the barcodes is {total_count}")

    long_barcode = "".join(barcodes)
    long_count = instruction_count_for_barcode(long_barcode)
    print(f"The total instructions for the long barcode is {long_count}")


if __name__ == "__main__":
    main()
