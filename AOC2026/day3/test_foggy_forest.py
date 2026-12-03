from foggy_forest import count_boxes, count_rotated_boxes


def test_count_boxes():
    forests = [
        (
            """#...#
.....
.....
.....
#...#""",
            1,
        ),
        (
            """#.###
.##.#
##.##
.#.#.
.##.#""",
            1,
        ),
        (
            """#.#.#
.....
#.#.#
.....
#.#.#""",
            5,
        ),
        (
            """#####
#####
#####
#####
#####""",
            30,
        ),
    ]
    for forest, count in forests:
        assert count_boxes(forest) == count


def test_count_rotated_boxes():
    forests = [
        (
            """.#...
....#
.....
#....
...#.""",
            1,
        ),
        (
            """..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""",
            6,
        ),
        (
            """#.###
.##.#
##.##
.#.#.
.##.#""",
            5,
        ),
        (
            """#######
#######
#######
#######
#######
#######
#######""",
            196,
        ),
    ]
    for forest, count in forests:
        assert count_rotated_boxes(forest) == count
