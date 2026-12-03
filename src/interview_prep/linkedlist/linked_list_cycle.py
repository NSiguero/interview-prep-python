"""Linked List Cycle. Similar to LeetCode #141.

Tell whether following next pointers from the head ever loops back to a node
already visited, instead of ending at None.

Idea: Floyd's tortoise and hare. A slow pointer moves 1 step, a fast one moves 2;
if there is a cycle they must meet, otherwise fast reaches None.

Time O(n), space O(1).
"""

from interview_prep.linkedlist.list_node import ListNode


def has_cycle(head: ListNode | None) -> bool:
    slow: ListNode | None = head
    fast: ListNode | None = head
    while fast is not None and fast.next is not None:
        slow = slow.next if slow is not None else None
        fast = fast.next.next
        if slow is fast:
            return True
    return False
