# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0200-0299/0222.Count%20Complete%20Tree%20Nodes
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
    def countNodes(self, root: Optional[TreeNode]) -> int:
        def height(node: Optional[TreeNode]) -> int:
            depth = 0
            while node:
                depth += 1
                node = node.left
            return depth

        total = 0
        while root:
            left, right = height(root.left), height(root.right)
            # Count the perfect subtree and the root in one step.
            if left == right:
                total += 1 << left
                root = root.right
            else:
                total += 1 << right
                root = root.left
        return total

    def run(self):
        # Time Complexity: O(log^2(n))
        # Space Complexity: O(1)

        assert self.countNodes(tree([1, 2, 3, 4, 5, 6])) == 6
        assert self.countNodes(tree([])) == 0
        assert self.countNodes(tree([1])) == 1
        for size in range(128):
            assert self.countNodes(tree(list(range(size)))) == size
