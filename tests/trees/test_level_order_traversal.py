from interview_prep.trees.level_order_traversal import level_order
from interview_prep.trees.tree_node import TreeNode


def test_balanced_tree() -> None:
    root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    assert level_order(root) == [[3], [9, 20], [15, 7]]


def test_empty_tree() -> None:
    assert level_order(None) == []


def test_single_node() -> None:
    assert level_order(TreeNode(1)) == [[1]]


def test_skewed_tree() -> None:
    root = TreeNode(1, None, TreeNode(2, None, TreeNode(3)))
    assert level_order(root) == [[1], [2], [3]]


def test_duplicates_and_negatives() -> None:
    root = TreeNode(-1, TreeNode(-1), TreeNode(0))
    assert level_order(root) == [[-1], [-1, 0]]
