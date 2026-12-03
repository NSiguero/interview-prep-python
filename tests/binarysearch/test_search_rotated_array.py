from interview_prep.binarysearch.search_rotated_array import search

ROTATED = [4, 5, 6, 7, 0, 1, 2]


def test_finds_every_element() -> None:
    for i, value in enumerate(ROTATED):
        assert search(ROTATED, value) == i


def test_missing_target() -> None:
    assert search(ROTATED, 3) == -1


def test_empty_list() -> None:
    assert search([], 1) == -1


def test_single_element() -> None:
    assert search([1], 1) == 0
    assert search([1], 0) == -1


def test_not_rotated_and_two_elements() -> None:
    assert search([1, 2, 3, 4, 5], 4) == 3
    assert search([3, 1], 1) == 1


def test_negatives() -> None:
    assert search([2, -3, -1, 0, 1], -3) == 1
