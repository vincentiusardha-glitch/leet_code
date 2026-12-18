# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2458.Height%20of%20Binary%20Tree%20After%20Subtree%20Removal%20Queries
from collections import defaultdict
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
    def treeQueries(self, root: Optional[TreeNode], queries: list[int]) -> list[int]:
        def f(root):
            if root is None:
                return 0
            l, r = f(root.left), f(root.right)
            d[root] = 1 + max(l, r)
            return d[root]

        def dfs(root, depth, rest):
            if root is None:
                return
            depth += 1
            res[root.val] = rest
            dfs(root.left, depth, max(rest, depth + d[root.right]))
            dfs(root.right, depth, max(rest, depth + d[root.left]))

        d = defaultdict(int)
        f(root)
        res = [0] * (len(d) + 1)
        dfs(root, -1, 0)
        return [res[v] for v in queries]

    def run(self):
        # Time Complexity: O(n+q)
        # Space Complexity: O(n)

        def tree(values: list) -> TreeNode:
            nodes = iter(TreeNode(v) if v is not None else None for v in values)
            root = next(nodes)
            queue = [root]
            for node in queue:
                node.left = next(nodes, None)
                node.right = next(nodes, None)
                queue.extend(c for c in (node.left, node.right) if c)
            return root

        assert self.treeQueries(
            tree([1, 3, 4, 2, None, 6, 5, None, None, None, None, None, 7]), [4]
        ) == [2]
        assert self.treeQueries(tree([5, 8, 9, 2, 1, 3, 7, 4, 6]), [3, 2, 4, 8]) == [
            3,
            2,
            3,
            2,
        ]
