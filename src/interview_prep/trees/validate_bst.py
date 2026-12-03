"""Validate Binary Search Tree. Similar to LeetCode #98.

Check that for every node, all values in its left subtree are strictly smaller
and all values in its right subtree are strictly larger (so no duplicates).

Idea: DFS carrying an open interval (low, high) that each node must fall inside;
going left tightens high, going right tightens low. Comparing only with the parent
is the classic bug. Infinity bounds avoid special cases for extreme values.

Time O(n), space O(h) for recursion depth h.
"""

import math

from interview_prep.trees.tree_node import TreeNode


def is_valid_bst(root: TreeNode | None) -> bool:
    def check(node: TreeNode | None, low: float, high: float) -> bool:
        if node is None:
            return True
        if not low < node.val < high:
            return False
        return check(node.left, low, node.val) and check(node.right, node.val, high)

    return check(root, -math.inf, math.inf)
