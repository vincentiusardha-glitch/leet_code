# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3300-3399/3319.K-th%20Largest%20Perfect%20Subtree%20Size%20in%20Binary%20Tree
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
    def kthLargestPerfectSubtree(self, root: Optional[TreeNode], k: int) -> int:
        def dfs(root: Optional[TreeNode]) -> int:
            if root is None:
                return 0
            l, r = dfs(root.left), dfs(root.right)
            if l < 0 or l != r:
                return -1
            cnt = l + r + 1
            nums.append(cnt)
            return cnt

        nums = []
        dfs(root)
        if len(nums) < k:
            return -1
        nums.sort(reverse=True)
        return nums[k - 1]

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(n)

        assert self.kthLargestPerfectSubtree(tree([5, 3, 6, 5, 2, 5, 7, 1, 8, None, None, 6, 8]), 2) == 3
        assert self.kthLargestPerfectSubtree(tree([1, 2, 3, 4, 5, 6, 7]), 1) == 7
        assert self.kthLargestPerfectSubtree(tree([1, 2, 3, None, 4]), 3) == -1
