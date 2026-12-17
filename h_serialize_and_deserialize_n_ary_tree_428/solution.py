from __future__ import annotations
from collections import deque


class Node:
    def __init__(self, val: int = 0, children: list[Node] | None = None):
        self.val = val
        self.children = children or []


class Codec:
    def serialize(self, root: Node | None) -> str:
        if not root:
            return ""
        queue = deque([root])
        tokens = []
        while queue:
            cur = queue.popleft()
            children = cur.children or []
            tokens.extend([str(cur.val), str(len(children))])
            queue.extend(children)
        return " ".join(tokens)

    def deserialize(self, data: str) -> Node | None:
        if not data:
            return None
        tokens = iter(map(int, data.split()))
        root = Node(next(tokens))
        queue = deque([(root, next(tokens))])
        while queue:
            parent, count = queue.popleft()
            for _ in range(count):
                child = Node(next(tokens))
                parent.children.append(child)
                queue.append((child, next(tokens)))
        return root


class Solution:
    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)
        codec = Codec()
        root = Node(1, [Node(2, [Node(4)]), Node(3)])
        encoded = codec.serialize(root)
        copy = codec.deserialize(encoded)
        assert encoded == "1 2 2 1 3 0 4 0"
        assert copy.children[0].children[0].val == 4
        assert codec.serialize(copy) == encoded
        assert codec.deserialize(codec.serialize(None)) == None
