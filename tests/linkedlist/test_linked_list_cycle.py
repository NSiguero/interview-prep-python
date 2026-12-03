from interview_prep.linkedlist.linked_list_cycle import has_cycle
from interview_prep.linkedlist.list_node import ListNode, build


def tail_of(head: ListNode) -> ListNode:
    cur = head
    while cur.next is not None:
        cur = cur.next
    return cur


def test_empty_list() -> None:
    assert not has_cycle(None)


def test_no_cycle() -> None:
    assert not has_cycle(build([1, 2, 3, 4]))
    assert not has_cycle(build([1]))


def test_cycle_back_to_head() -> None:
    head = build([1, 2, 3])
    assert head is not None
    tail_of(head).next = head
    assert has_cycle(head)


def test_cycle_in_the_middle() -> None:
    head = build([1, 2, 3, 4, 5])
    assert head is not None and head.next is not None
    tail_of(head).next = head.next.next
    assert has_cycle(head)


def test_single_node_pointing_to_itself() -> None:
    head = ListNode(9)
    head.next = head
    assert has_cycle(head)


def test_equal_values_without_cycle() -> None:
    assert not has_cycle(build([1, 1, 1, 1]))
