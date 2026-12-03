from interview_prep.heap.top_k_frequent import top_k


def test_basic_case() -> None:
    assert sorted(top_k([1, 1, 1, 2, 2, 3], 2)) == [1, 2]


def test_empty_input_and_zero_k() -> None:
    assert top_k([], 3) == []
    assert top_k([1, 2], 0) == []


def test_single_element() -> None:
    assert top_k([1], 1) == [1]


def test_negatives_and_duplicates() -> None:
    assert sorted(top_k([-1, -1, -1, 4, 4, 0, 7], 2)) == [-1, 4]


def test_k_larger_than_distinct_values_returns_all() -> None:
    assert sorted(top_k([5, 6, 6], 10)) == [5, 6]
