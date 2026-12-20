# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0100-0199/0116.Populating%20Next%20Right%20Pointers%20in%20Each%20Node
from collections import deque


class Node:
    def __init__(self, val=None, left=None, right=None, next=None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next


"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next
"""


class Solution:
    def connect(self, root: "Optional[Node]") -> "Optional[Node]":
        if root is None:
            return root
        q = deque([root])
        while q:
            p = None
            for _ in range(len(q)):
                node = q.popleft()
                if p:
                    p.next = node
                p = node
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
        return root

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        root = self.connect(Node(1, Node(2), Node(3)))
        assert root.left.next is root.right and root.right.next is None
