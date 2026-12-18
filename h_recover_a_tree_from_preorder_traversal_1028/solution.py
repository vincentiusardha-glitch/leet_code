class TreeNode:
    def __init__(self, val: int, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def recoverFromPreorder(self, traversal: str) -> TreeNode:
        path = []
        i = 0
        while i < len(traversal):
            start = i
            while traversal[i] == "-":
                i += 1
            depth = i - start
            start = i
            while i < len(traversal) and traversal[i].isdigit():
                i += 1
            node = TreeNode(int(traversal[start:i]))
            del path[depth:]
            if path:
                parent = path[-1]
                if parent.left is None:
                    parent.left = node
                else:
                    parent.right = node
            path.append(node)
        return path[0]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        root = self.recoverFromPreorder("1-2--3--4-5--6--7")
        assert (root.val, root.left.val, root.right.val) == (1, 2, 5)
        assert (
            root.left.left.val,
            root.left.right.val,
            root.right.left.val,
            root.right.right.val,
        ) == (3, 4, 6, 7)
        assert self.recoverFromPreorder("10-25").left.val == 25
