from word_pass import get_password, step


def test_step():
    input = "abcde"
    first_step = step(input, 1)
    assert first_step == "abcdea"
    second_step = step(first_step, 2)
    assert second_step == "abcdeacb"


def test_get_password():
    assert get_password("abcde", 60, 8) == "dceacbed"
    assert get_password("abcde", 100_000_000_000_000, 8) == "edebcaac"
