import argparse
from pathlib import Path

COLORS = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}


def distance(start, end):
    if start == end:
        return len(COLORS)
    return (COLORS[end] - COLORS[start] + len(COLORS)) % len(COLORS)


def programme_distance(programme, start="r"):
    running = 0
    for target in programme:
        running += distance(start, target)
        start = target
    return running


def get_next_furthest(current, counter):
    maximal = None
    maximal_distance = 0
    for letter in counter:
        d = distance(current, letter)
        if d > maximal_distance:
            maximal = letter
            maximal_distance = d
    return maximal, maximal_distance


def maximal_programme_distance(programme, start="r"):
    counter = {}
    for letter in programme:
        if letter not in counter:
            counter[letter] = 0
        counter[letter] += 1

    running = 0
    while counter:
        next, add = get_next_furthest(start, counter)
        counter[next] -= 1
        if counter[next] == 0:
            del counter[next]
        start = next
        running += add
    return running


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("file", type=Path)

    args = parser.parse_args()

    programme = args.file.read_text().strip()

    distance = programme_distance(programme)
    print(f"The distance travelled is {distance}")
    maximal_distance = maximal_programme_distance(programme)
    print(f"The maximal distance travelled is {maximal_distance}")


if __name__ == "__main__":
    main()
