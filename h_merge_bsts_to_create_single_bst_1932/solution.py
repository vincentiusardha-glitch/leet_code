from math import inf
from typing import Optional


class TreeNode:
    def __init__(self, val: int, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def canMerge(self, trees: list[TreeNode]) -> Optional[TreeNode]:
        roots = {t.val: t for t in trees}
        leaves = {c.val for t in trees for c in (t.left, t.right) if c}
        candidates = roots.keys() - leaves
        if len(candidates) != 1:
            return None
        root = roots.pop(candidates.pop())
        stack = [(root, -inf, inf)]
        while stack:
            t, lo, hi = stack.pop()
            if not lo < t.val < hi:
                return None
            if not t.left and not t.right and t.val in roots:
                child = roots.pop(t.val)
                t.left, t.right = child.left, child.right
            if t.left:
                stack.append((t.left, lo, t.val))
            if t.right:
                stack.append((t.right, t.val, hi))
        return None if roots else root

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        root = self.canMerge(
            [
                TreeNode(2, TreeNode(1)),
                TreeNode(3, TreeNode(2), TreeNode(5)),
                TreeNode(5, TreeNode(4)),
            ]
        )
        assert root.val == 3 and root.left.left.val == 1 and root.right.left.val == 4
        assert self.canMerge([TreeNode(1), TreeNode(2)]) is None
