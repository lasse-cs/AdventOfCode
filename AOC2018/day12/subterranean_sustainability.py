import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    args = parser.parse_args()

    state = set()
    initial, _, *rest = args.input.read_text().splitlines()
    _, initial_setup = initial.split(": ")
    for pot, contents in enumerate(initial_setup):
        if contents == "#":
            state.add(pot)
    rules = set()
    for rule_line in rest:
        if rule_line[-1] != "#":
            continue
        rules.add(rule_line[:5])

    assert "....." not in rules
    assert "....#" not in rules
    assert "#...." not in rules
    for i in range(20):
        running = "....."
        min_pot, max_pot = min(state), max(state)
        if i % 1_000 == 0:
            print(max_pot - min_pot)
            print(f"{i=}: {min_pot=}")
            print(i - min_pot)
            print(len(state))
            print(sum(state) - min_pot * len(state))  # 4170
            # min_pot = i - 90
            # len_state = 45
            # => sum(state) = (i - 90) * 45 + 4170
        next_state = set()
        for center_pot in range(min_pot - 3, max_pot + 4):
            running = running[1:] + ("#" if center_pot + 2 in state else ".")
            if running in rules:
                next_state.add(center_pot)
        state = next_state

    print(sum(state))
    print((50_000_000_000 - 90) * 45 + 4170)


if __name__ == "__main__":
    main()
