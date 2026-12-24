# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2900-2999/2924.Find%20Champion%20II


class Solution:
    def findChampion(self, n: int, edges: list[list[int]]) -> int:
        indeg = [0] * n
        for _, v in edges:
            indeg[v] += 1
        return -1 if indeg.count(0) != 1 else indeg.index(0)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.findChampion(3, [[0, 1], [1, 2]]) == 0
        assert self.findChampion(4, [[0, 2], [1, 3], [1, 2]]) == -1
