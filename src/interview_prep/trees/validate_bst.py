"""Validate Binary Search Tree. Similar to LeetCode #98.

Check that for every node, all values in its left subtree are strictly smaller
and all values in its right subtree are strictly larger (so no duplicates).

Idea: DFS (explicit stack, so a degenerate deep tree cannot hit Python's
recursion limit) carrying an open interval (low, high) that each node must fall inside;
going left tightens high, going right tightens low. Comparing only with the parent
is the classic bug. Infinity bounds avoid special cases for extreme values.

Time O(n), space O(h) for tree height h.
"""

import math

from interview_prep.trees.tree_node import TreeNode


def is_valid_bst(root: TreeNode | None) -> bool:
    stack: list[tuple[TreeNode | None, float, float]] = [(root, -math.inf, math.inf)]
    while stack:
        node, low, high = stack.pop()
        if node is None:
            continue
        if not low < node.val < high:
            return False
        stack.append((node.left, low, node.val))
        stack.append((node.right, node.val, high))
    return True
