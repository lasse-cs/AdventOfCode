import argparse
from pathlib import Path


def number_button(number):
    return lambda value: int(f"{value}{number}")


def multiply_button(by):
    return lambda value: value * by


def divide_button(by):
    def divide(value):
        if value == 0:
            return 0
        return value // by

    return divide


def replace_button(frm, to):
    return lambda value: int(str(value).replace(str(frm), str(to)))


def octal_button(value):
    if value == 0:
        return 0
    newvalue = []
    while value:
        value, r = divmod(value, 8)
        newvalue.append(r)
    return int("".join(str(x) for x in newvalue[::-1]))


def bksp_button(value):
    return value // 10


def parse_button(input):
    input = input.strip("[]")
    if input == "oct":
        return octal_button
    if input == "bksp":
        return bksp_button
    if "*" in input:
        return multiply_button(int(input[1:]))
    if "/" in input:
        return divide_button(int(input[1:]))
    if "->" in input:
        idx = input.index("->")
        return replace_button(int(input[:idx]), int(input[idx + 2 :]))
    return number_button(int(input))


def get_reachable_number_sum(buttons):
    seen = {0: {0}}
    for iteration in range(1, 4):
        seen[iteration] = set()
        for value in seen[iteration - 1]:
            for button in buttons:
                seen[iteration].add(button(value))

    result = seen[0]
    for iteration in range(1, 4):
        result.update(seen[iteration])
    return sum(result)


def get_four_digit_reachable_sum(buttons):
    completed = {0}
    new = {0}
    while new:
        next = set()
        for number in new:
            for button in buttons:
                value = button(number)
                if value >= 10_000:
                    continue
                if value not in completed:
                    next.add(value)
        completed |= new
        new = next
    return sum(completed)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)

    args = parser.parse_args()
    buttons = [parse_button(b) for b in args.input.read_text().strip().split(" ")]
    total = get_reachable_number_sum(buttons)
    print(f"The sum of reachable numbers is {total}")
    all = get_four_digit_reachable_sum(buttons)
    print(f"The sum of all four digit reachable_numbers is {all}")


if __name__ == "__main__":
    main()
