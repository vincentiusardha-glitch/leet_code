from __future__ import annotations


class TreeNode:
    def __init__(
        self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None
    ):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def minCameraCover(self, root: TreeNode | None) -> int:
        uncovered, camera, covered = range(3)
        state = {None: covered}
        count = 0
        stack = [(root, False)]
        while stack:
            node, visited = stack.pop()
            if not node:
                continue
            if not visited:
                stack.extend([(node, True), (node.left, False), (node.right, False)])
                continue
            children = (state[node.left], state[node.right])
            if uncovered in children:
                state[node] = camera
                count += 1
            elif camera in children:
                state[node] = covered
            else:
                state[node] = uncovered
        return count + (state[root] == uncovered)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minCameraCover(TreeNode(0, TreeNode(), TreeNode())) == 1
        assert self.minCameraCover(TreeNode()) == 1
        assert (
            self.minCameraCover(TreeNode(0, TreeNode(0, TreeNode(0, TreeNode())))) == 2
        )
