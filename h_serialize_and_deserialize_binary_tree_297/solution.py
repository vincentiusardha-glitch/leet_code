from __future__ import annotations
from collections import deque


class TreeNode:
    def __init__(
        self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None
    ):
        self.val = val
        self.left = left
        self.right = right


class Codec:
    def serialize(self, root: TreeNode | None) -> str:
        queue = deque([root])
        tokens = []
        while queue:
            node = queue.popleft()
            if node is None:
                tokens.append("#")
            else:
                tokens.append(str(node.val))
                queue.extend([node.left, node.right])
        return ",".join(tokens)

    def deserialize(self, data: str) -> TreeNode | None:
        tokens = iter(data.split(","))
        first = next(tokens)
        if first == "#":
            return None
        root = TreeNode(int(first))
        queue = deque([root])
        while queue:
            node = queue.popleft()
            left, right = next(tokens), next(tokens)
            if left != "#":
                node.left = TreeNode(int(left))
                queue.append(node.left)
            if right != "#":
                node.right = TreeNode(int(right))
                queue.append(node.right)
        return root


class Solution:
    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)
        codec = Codec()
        root = TreeNode(1, None, TreeNode(-2))
        copy = codec.deserialize(codec.serialize(root))
        assert codec.serialize(root) == "1,#,-2,#,#"
        assert copy.left == None
        assert copy.right.val == -2
        assert codec.serialize(copy) == codec.serialize(root)
        assert codec.deserialize(codec.serialize(None)) == None
