# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0600-0699/0623.Add%20One%20Row%20to%20Tree
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


def tree(items):
    nodes = [TreeNode(x) if x is not None else None for x in items]
    children = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(children, None)
            node.right = next(children, None)
    return nodes[0] if nodes else None


def levels(root):
    queue = [root]
    result = []
    for node in queue:
        result.append(node.val if node else None)
        if node:
            queue.extend((node.left, node.right))
    while result and result[-1] is None:
        result.pop()
    return result


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def addOneRow(
        self, root: Optional[TreeNode], val: int, depth: int
    ) -> Optional[TreeNode]:
        def dfs(root, d):
            if root is None:
                return
            if d == depth - 1:
                root.left = TreeNode(val, root.left, None)
                root.right = TreeNode(val, None, root.right)
                return
            dfs(root.left, d + 1)
            dfs(root.right, d + 1)

        if depth == 1:
            return TreeNode(val, root)
        dfs(root, 1)
        return root

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert levels(self.addOneRow(tree([4, 2, 6, 3, 1, 5]), 1, 2)) == [4, 1, 1, 2, None, None, 6, 3, 1, 5]
        assert levels(self.addOneRow(tree([4, 2, None, 3, 1]), 1, 3)) == [4, 2, None, 1, 1, 3, None, None, 1]
