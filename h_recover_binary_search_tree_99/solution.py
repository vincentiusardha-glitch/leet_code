from __future__ import annotations


class TreeNode:
    def __init__(
        self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None
    ):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def recoverTree(self, root: TreeNode | None) -> None:
        stack = []
        prev = first = second = None
        while stack or root:
            while root:
                stack.append(root)
                root = root.left
            root = stack.pop()
            if prev and prev.val > root.val:
                if first is None:
                    first = prev
                second = root
            prev = root
            root = root.right
        if first and second:
            first.val, second.val = second.val, first.val

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(h) where h is tree height
        a = TreeNode(2, TreeNode(3), TreeNode(1))
        b = TreeNode(1, TreeNode(2))
        self.recoverTree(a)
        self.recoverTree(b)
        assert (a.left.val, a.val, a.right.val) == (1, 2, 3)
        assert (b.val, b.left.val) == (2, 1)
