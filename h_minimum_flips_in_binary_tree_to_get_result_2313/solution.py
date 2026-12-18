# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2313.Minimum%20Flips%20in%20Binary%20Tree%20to%20Get%20Result
from math import inf
from typing import Optional


class TreeNode:
    def __init__(self, val: int, left=None, right=None):
        self.val, self.left, self.right = val, left, right


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minimumFlips(self, root: Optional[TreeNode], result: bool) -> int:
        def dfs(root: Optional[TreeNode]) -> (int, int):
            if root is None:
                return inf, inf
            x = root.val
            if x in (0, 1):
                return x, x ^ 1
            l, r = dfs(root.left), dfs(root.right)
            if x == 2:
                return l[0] + r[0], min(l[0] + r[1], l[1] + r[0], l[1] + r[1])
            if x == 3:
                return min(l[0] + r[0], l[0] + r[1], l[1] + r[0]), l[1] + r[1]
            if x == 4:
                return min(l[0] + r[0], l[1] + r[1]), min(l[0] + r[1], l[1] + r[0])
            return min(l[1], r[1]), min(l[0], r[0])

        return dfs(root)[int(result)]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(h)

        def tree(values: list) -> TreeNode:
            nodes = iter(TreeNode(v) if v is not None else None for v in values)
            root = next(nodes)
            queue = [root]
            for node in queue:
                node.left = next(nodes, None)
                node.right = next(nodes, None)
                queue.extend(c for c in (node.left, node.right) if c)
            return root

        assert self.minimumFlips(tree([3, 5, 4, 2, None, 1, 1, 1, 0]), True) == 2
        assert self.minimumFlips(tree([0]), False) == 0
