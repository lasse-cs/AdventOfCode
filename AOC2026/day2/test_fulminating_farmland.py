from fulminating_farmland import programme_distance, maximal_programme_distance


def test_programme_distance():
    assert programme_distance("roygbv") == 11
    assert programme_distance("vbgyor") == 30
    assert programme_distance("vvvvvv") == 35


def test_maximal_programme_distance():
    assert maximal_programme_distance("rybryb") == 32
    assert maximal_programme_distance("vrvbvg") == 33
    assert maximal_programme_distance("groovyyoyo") == 55
    assert maximal_programme_distance("roygbvroygbvroygbv") == 103
