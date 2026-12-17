from __future__ import annotations


class TreeNode:
    def __init__(
        self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None
    ):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def verticalTraversal(self, root: TreeNode) -> list[list[int]]:
        stack = [(root, 0, 0)]
        points = []
        while stack:
            node, x, y = stack.pop()
            points.append((x, y, node.val))
            if node.left:
                stack.append((node.left, x - 1, y + 1))
            if node.right:
                stack.append((node.right, x + 1, y + 1))
        columns = []
        previous = None
        for x, y, val in sorted(points):
            if previous != x:
                columns.append([])
                previous = x
            columns[-1].append(val)
        return columns

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)
        root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
        tie = TreeNode(1, TreeNode(2, None, TreeNode(6)), TreeNode(3, TreeNode(5)))
        assert self.verticalTraversal(root) == [[9], [3, 15], [20], [7]]
        assert self.verticalTraversal(TreeNode(1)) == [[1]]
        assert self.verticalTraversal(tie) == [[2], [1, 5, 6], [3]]
