"""Binary Tree Level Order Traversal (BFS). Similar to LeetCode #102.

Return the node values of a binary tree grouped by depth, from the root down,
and left to right inside each level.

Idea: BFS with a queue. At each round, the queue size is exactly the number of
nodes in the current level, so process that many and enqueue their children.

Time O(n), space O(w) where w is the maximum width of the tree.
"""

from collections import deque

from interview_prep.trees.tree_node import TreeNode


def level_order(root: TreeNode | None) -> list[list[int]]:
    if root is None:
        return []
    levels: list[list[int]] = []
    queue: deque[TreeNode] = deque([root])
    while queue:
        level: list[int] = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        levels.append(level)
    return levels
