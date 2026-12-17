from __future__ import annotations


class TreeNode:
    def __init__(
        self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None
    ):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def closestKValues(self, root: TreeNode | None, target: float, k: int) -> list[int]:
        lower, upper = [], []
        while root:
            if root.val <= target:
                lower.append(root)
                root = root.right
            else:
                upper.append(root)
                root = root.left
        result = []
        for _ in range(k):
            if not upper or (
                lower and target - lower[-1].val <= upper[-1].val - target
            ):
                node = lower.pop()
                result.append(node.val)
                node = node.left
                while node:
                    lower.append(node)
                    node = node.right
            else:
                node = upper.pop()
                result.append(node.val)
                node = node.right
                while node:
                    upper.append(node)
                    node = node.left
        return result

    def run(self):
        # Time Complexity: O(h + k) for height h
        # Space Complexity: O(h) excluding output
        root = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)), TreeNode(5))
        assert self.closestKValues(root, 3.7, 2) == [4, 3]
        assert self.closestKValues(TreeNode(1), 0.1, 1) == [1]
        assert self.closestKValues(root, 6, 4) == [5, 4, 3, 2]
