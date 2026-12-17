from __future__ import annotations
from collections import deque


class Node:
    def __init__(self, val: int = 0, children: list[Node] | None = None):
        self.val = val
        self.children = children or []


class TreeNode:
    def __init__(self, val: int):
        self.val = val
        self.left = self.right = None


class Codec:
    def encode(self, root: Node | None) -> TreeNode | None:
        if not root:
            return None
        result = TreeNode(root.val)
        stack = [(root, result)]
        while stack:
            source, target = stack.pop()
            previous = None
            for child in source.children or []:
                new = TreeNode(child.val)
                if previous:
                    previous.right = new
                else:
                    target.left = new
                stack.append((child, new))
                previous = new
        return result

    def decode(self, data: TreeNode | None) -> Node | None:
        if not data:
            return None
        root = Node(data.val)
        stack = [(data, root)]
        while stack:
            source, target = stack.pop()
            child = source.left
            while child:
                new = Node(child.val)
                target.children.append(new)
                stack.append((child, new))
                child = child.right
        return root


class Solution:
    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)
        codec = Codec()
        root = Node(1, [Node(2, [Node(4)]), Node(3)])
        encoded = codec.encode(root)
        copy = codec.decode(encoded)
        assert encoded.left.right.val == 3
        assert encoded.left.left.val == 4
        assert [child.val for child in copy.children] == [2, 3]
        assert copy.children[0].children[0].val == 4
        assert codec.decode(codec.encode(None)) == None
