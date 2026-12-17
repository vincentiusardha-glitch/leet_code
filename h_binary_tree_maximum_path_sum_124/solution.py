from __future__ import annotations


class TreeNode:
    def __init__(
        self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None
    ):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def maxPathSum(self, root: TreeNode) -> int:
        best = root.val
        gain = {None: 0}
        stack = [(root, False)]
        while stack:
            node, visited = stack.pop()
            if visited:
                left, right = gain[node.left], gain[node.right]
                best = max(best, node.val + left + right)
                gain[node] = max(0, node.val + max(left, right))
            else:
                stack.append((node, True))
                for child in (node.left, node.right):
                    if child:
                        stack.append((child, False))
        return best

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)
        root = TreeNode(-10, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
        assert self.maxPathSum(root) == 42
        assert self.maxPathSum(TreeNode(-3)) == -3
