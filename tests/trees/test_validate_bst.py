from interview_prep.trees.tree_node import TreeNode
from interview_prep.trees.validate_bst import is_valid_bst


def test_valid_tree() -> None:
    assert is_valid_bst(TreeNode(2, TreeNode(1), TreeNode(3)))


def test_empty_and_single() -> None:
    assert is_valid_bst(None)
    assert is_valid_bst(TreeNode(0))


def test_right_child_smaller_than_root() -> None:
    root = TreeNode(5, TreeNode(1), TreeNode(4, TreeNode(3), TreeNode(6)))
    assert not is_valid_bst(root)


def test_deep_node_violates_ancestor() -> None:
    # 6 sits in the left subtree of 5 even though it is the right child of 3
    root = TreeNode(5, TreeNode(3, None, TreeNode(6)), TreeNode(8))
    assert not is_valid_bst(root)


def test_duplicates_are_invalid() -> None:
    assert not is_valid_bst(TreeNode(2, TreeNode(2), None))
    assert not is_valid_bst(TreeNode(2, None, TreeNode(2)))


def test_large_values_and_negatives() -> None:
    assert is_valid_bst(TreeNode(-(2**31), None, TreeNode(2**31 - 1)))
    assert is_valid_bst(TreeNode(-1, TreeNode(-5), TreeNode(3)))


def test_degenerate_deep_tree_does_not_recurse() -> None:
    root = TreeNode(0)
    node = root
    for value in range(1, 5000):
        node.right = TreeNode(value)
        node = node.right
    assert is_valid_bst(root)
