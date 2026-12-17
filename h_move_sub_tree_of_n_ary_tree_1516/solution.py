class Node:
    def __init__(self, val: int):
        self.val = val
        self.children = []


class Solution:
    def moveSubTree(self, root: "Node", p: "Node", q: "Node") -> "Node":
        parent = {root: None}
        stack = [root]
        while stack:
            cur = stack.pop()
            for child in cur.children:
                parent[child] = cur
                stack.append(child)
        if parent[p] is q:
            return root
        cur = q
        while cur and cur is not p:
            cur = parent[cur]
        if cur is p:
            parent[q].children.remove(q)
            if p is root:
                root = q
            else:
                siblings = parent[p].children
                siblings[siblings.index(p)] = q
        else:
            parent[p].children.remove(p)
        q.children.append(p)
        return root

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        root, p, q = map(Node, [1, 2, 3])
        root.children = [p, q]
        assert self.moveSubTree(root, p, q) is root
        assert root.children == [q] and q.children == [p]
        assert self.moveSubTree(root, root, p) is p
        assert p.children == [root] and not q.children
