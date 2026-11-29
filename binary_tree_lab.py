from typing import Optional

class TreeNode:
    def __init__(self, val: int):
        self.val = val
        self.left: Optional['TreeNode'] = None
        self.right: Optional['TreeNode'] = None

def max_depth(root: Optional[TreeNode]) -> int:
    """Count the nodes along the longest path from the root to a leaf."""
    if root is None:
        return 0

    left_depth = max_depth(root.left)
    right_depth = max_depth(root.right)

    # Count the current node plus the deeper of its two subtrees.
    return 1 + max(left_depth, right_depth)


def lowest_common_ancestor(root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    """Find the deepest node in the BST that contains both targets below or at it."""
    if p.val < root.val and q.val < root.val:
        return lowest_common_ancestor(root.left, p, q)

    if p.val > root.val and q.val > root.val:
        return lowest_common_ancestor(root.right, p, q)

    # The targets split across branches, or one is the current node.
    return root