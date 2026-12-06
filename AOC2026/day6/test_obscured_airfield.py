from obscured_airfield import find_middle_element


def test_find_middle_element():
    adjacencies = {
        4: {1, 9},
        9: {4, 2, 6},
        2: {9, 5},
        1: {4, 3, 6},
        6: {1, 9, 8, 5},
        5: {2, 6, 7},
        3: {1, 8},
        8: {3, 6, 7},
        7: {8, 5},
    }
    assert find_middle_element(adjacencies) == 6
