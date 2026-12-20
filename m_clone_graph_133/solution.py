# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0100-0199/0133.Clone%20Graph
from collections import defaultdict


class Node:
    def __init__(self, val=None, neighbors=None):
        self.val = val
        self.neighbors = neighbors or []


"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from typing import Optional


class Solution:
    def cloneGraph(self, node: Optional["Node"]) -> Optional["Node"]:
        def dfs(node):
            if node is None:
                return None
            if node in g:
                return g[node]
            cloned = Node(node.val)
            g[node] = cloned
            for nxt in node.neighbors:
                cloned.neighbors.append(dfs(nxt))
            return cloned

        g = defaultdict()
        return dfs(node)

    def run(self):
        # Time Complexity: O(V+E)
        # Space Complexity: O(V+E)

        a, b = Node(1), Node(2)
        a.neighbors, b.neighbors = [b], [a]
        copy = self.cloneGraph(a)
        assert copy is not a and copy.neighbors[0] is not b
        assert copy.neighbors[0].val == 2 and copy.neighbors[0].neighbors == [copy]
