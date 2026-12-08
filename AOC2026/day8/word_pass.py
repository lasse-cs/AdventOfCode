import argparse
import math
from pathlib import Path


def step(input, number):
    return input + input[number - 1 : 2 * number - 1][::-1]


def get_password(seed, start, length):
    steps_required = get_steps_required_for_desired_length(seed, start, length)
    # Get the length on the step before
    length_before_last_step = get_length_after_steps(seed, steps_required - 1)

    # The final step then adds (python index) length_before_last_step ... length_before_last_step + steps_required - 2
    # The items added are from the (python index) 2 * steps_required - 2 ... steps_required - 1 in the seed

    # Want to extract start - 1 -> start + length - 2
    # It is not required that the letters were entirely added in the last step
    # The beginning of the password might have been added in the step before that.

    step_count = 1
    while len(seed) <= 2 * steps_required - 1:
        seed = step(seed, step_count)
        step_count += 1
    skip = start - length_before_last_step - 1
    password = ""
    if skip < 0:
        skip = -skip
        password = seed[steps_required - 2 : steps_required - 2 + skip][::-1]
        length = length - skip
        skip = 0
    return (
        password
        + seed[steps_required - 1 : 2 * steps_required - 1][::-1][skip : skip + length]
    )


def get_steps_required_for_desired_length(seed, start, length):
    # After step N the password has length seed_len + 1/2 * N * (N + 1)
    required_length = start + length - 1
    # This should be good enough estimate?
    maybe = int(math.sqrt(2 * (required_length - len(seed))))
    if 0.5 * maybe * (maybe + 1) < required_length - len(seed):
        return maybe + 1
    return maybe


def get_length_after_steps(seed, number):
    return len(seed) + number * (number + 1) // 2


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    args = parser.parse_args()

    text = args.input.read_text().strip()
    seed_line, start_line, length_line = text.splitlines()
    seed = seed_line.split(": ")[-1]
    start = int(start_line.split(": ")[-1])
    length = int(length_line.split(": ")[-1])

    password = get_password(seed, start, length)
    print(f"The password is {password}")
    start = start + 100_000_000_000_000
    password = get_password(seed, start, length)
    print(f"The secure password is {password}")


if __name__ == "__main__":
    main()
