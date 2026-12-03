from interview_prep.hashing.two_sum import two_sum


def test_basic_case() -> None:
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]


def test_duplicates_are_different_elements() -> None:
    assert two_sum([3, 3], 6) == [0, 1]


def test_negatives_and_zero() -> None:
    assert two_sum([-3, 4, 90, 3], 0) == [0, 3]


def test_cannot_reuse_same_element() -> None:
    assert two_sum([3, 2, 4], 6) == [1, 2]


def test_empty_and_single_have_no_pair() -> None:
    assert two_sum([], 5) == []
    assert two_sum([5], 5) == []
