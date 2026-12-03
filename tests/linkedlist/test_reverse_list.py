from interview_prep.linkedlist.list_node import build, to_list
from interview_prep.linkedlist.reverse_list import reverse


def test_basic_case() -> None:
    assert to_list(reverse(build([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]


def test_empty_list() -> None:
    assert reverse(None) is None


def test_single_node() -> None:
    assert to_list(reverse(build([7]))) == [7]


def test_two_nodes_with_duplicates_and_negatives() -> None:
    assert to_list(reverse(build([1, 2]))) == [2, 1]
    assert to_list(reverse(build([3, 3, -1]))) == [-1, 3, 3]
