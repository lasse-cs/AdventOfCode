from rythmic_factory import (
    bksp_button,
    divide_button,
    get_four_digit_reachable_sum,
    get_reachable_number_sum,
    multiply_button,
    number_button,
    octal_button,
    replace_button,
)


def test_number_button():
    number_three_button = number_button(3)
    assert number_three_button(0) == 3
    assert number_three_button(3) == 33


def test_multiply_button():
    multiply_eleven_button = multiply_button(11)
    assert multiply_eleven_button(0) == 0
    assert multiply_eleven_button(123) == 1353


def test_divide_button():
    divide_seven_button = divide_button(7)
    assert divide_seven_button(0) == 0
    assert divide_seven_button(118) == 16
    assert divide_seven_button(16) == 2


def test_replace_button():
    replace_one_eight_button = replace_button(1, 8)
    assert replace_one_eight_button(101) == 808
    replace_zero_eight_button = replace_button(0, 8)
    assert replace_zero_eight_button(0) == 8


def test_octal_button():
    assert octal_button(0) == 0
    assert octal_button(123) == 173
    assert octal_button(173) == 255


def test_bksp_button():
    assert bksp_button(0) == 0
    assert bksp_button(26) == 2
    assert bksp_button(2) == 0


def test_get_reachable_number_sum():
    buttons = [
        number_button(9),
        multiply_button(9),
        divide_button(2),
        replace_button(1, 9),
        octal_button,
        bksp_button,
    ]
    assert get_reachable_number_sum(buttons) == 4268


def test_get_four_digit_reachable_sum():
    buttons = [
        number_button(9),
        multiply_button(9),
        divide_button(2),
        replace_button(1, 9),
        octal_button,
        bksp_button,
    ]
    assert get_four_digit_reachable_sum(buttons) == 35332647
