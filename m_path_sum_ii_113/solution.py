# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0100-0199/0113.Path%20Sum%20II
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
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> list[list[int]]:
        def dfs(root, s):
            if root is None:
                return
            s += root.val
            t.append(root.val)
            if root.left is None and root.right is None and s == targetSum:
                ans.append(t[:])
            dfs(root.left, s)
            dfs(root.right, s)
            t.pop()

        ans = []
        t = []
        dfs(root, 0)
        return ans

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n^2)

        assert sorted(self.pathSum(tree([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, 5, 1]), 22)) == sorted([[5, 4, 11, 2], [5, 8, 4, 5]])
        assert sorted(self.pathSum(tree([1, 2, 3]), 5)) == sorted([])
        assert sorted(self.pathSum(tree([1, 2]), 0)) == sorted([])
