class Node:
    def __init__(self, val: str, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def expTree(self, s: str) -> "Node":
        nodes, ops = [], []
        priority = {"(": 0, "+": 1, "-": 1, "*": 2, "/": 2}

        def combine():
            right = nodes.pop()
            left = nodes.pop()
            nodes.append(Node(ops.pop(), left, right))

        for c in s:
            if c.isdigit():
                nodes.append(Node(c))
            elif c == "(":
                ops.append(c)
            elif c == ")":
                while ops[-1] != "(":
                    combine()
                ops.pop()
            else:
                while ops and priority[ops[-1]] >= priority[c]:
                    combine()
                ops.append(c)
        while ops:
            combine()
        return nodes[0]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        root = self.expTree("3*4-2*5")
        assert root.val == "-" and root.left.val == root.right.val == "*"
        assert self.expTree("(2+3)*4").left.val == "+"
        assert self.expTree("1-2-3").left.val == "-"
