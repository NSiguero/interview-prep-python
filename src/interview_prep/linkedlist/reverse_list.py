"""Reverse Linked List. Similar to LeetCode #206.

Reverse a singly linked list and return the new head.

Idea: walk the list once, pointing each node's next to the node before it.
Keep prev, cur, and save cur.next before overwriting it.

Time O(n), space O(1).
"""

from interview_prep.linkedlist.list_node import ListNode


def reverse(head: ListNode | None) -> ListNode | None:
    prev: ListNode | None = None
    cur = head
    while cur is not None:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev
