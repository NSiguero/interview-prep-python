from interview_prep.twopointers.container_with_most_water import max_area


def test_basic_case() -> None:
    assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49


def test_empty_and_single_hold_nothing() -> None:
    assert max_area([]) == 0
    assert max_area([5]) == 0


def test_two_walls() -> None:
    assert max_area([1, 1]) == 1


def test_zero_heights_and_duplicates() -> None:
    assert max_area([0, 0, 0]) == 0
    assert max_area([3, 3, 3, 3, 3]) == 12


def test_increasing_heights() -> None:
    assert max_area([1, 2, 3, 4, 5, 6]) == 9
