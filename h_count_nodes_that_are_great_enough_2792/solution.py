# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2792.Count%20Nodes%20That%20Are%20Great%20Enough
from typing import Optional
from heapq import heappop, heappush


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
    def countGreatEnoughNodes(self, root: Optional[TreeNode], k: int) -> int:
        def push(pq, x):
            heappush(pq, x)
            if len(pq) > k:
                heappop(pq)

        def dfs(root):
            if root is None:
                return []
            l, r = dfs(root.left), dfs(root.right)
            for x in r:
                push(l, x)
            if len(l) == k and -l[0] < root.val:
                nonlocal ans
                ans += 1
            push(l, -root.val)
            return l

        ans = 0
        dfs(root)
        return ans

    def run(self):
        # Time Complexity: O(n*k* log k)
        # Space Complexity: O(n*k)

        def tree(values: list) -> TreeNode:
            nodes = iter(TreeNode(v) if v is not None else None for v in values)
            root = next(nodes)
            queue = [root]
            for node in queue:
                node.left = next(nodes, None)
                node.right = next(nodes, None)
                queue.extend(c for c in (node.left, node.right) if c)
            return root

        assert self.countGreatEnoughNodes(tree([7, 6, 5, 4, 3, 2, 1]), 2) == 3
        assert self.countGreatEnoughNodes(tree([1, 2, 3]), 1) == 0
        assert self.countGreatEnoughNodes(tree([3, 2, 2]), 2) == 1
