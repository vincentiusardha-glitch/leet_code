# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1792.Maximum%20Average%20Pass%20Ratio
from heapq import heapify, heappop, heappush


class Solution:
    def maxAverageRatio(self, classes: list[list[int]], extraStudents: int) -> float:
        h = [(a / b - (a + 1) / (b + 1), a, b) for a, b in classes]
        heapify(h)
        for _ in range(extraStudents):
            _, a, b = heappop(h)
            a, b = a + 1, b + 1
            heappush(h, (a / b - (a + 1) / (b + 1), a, b))
        return sum(v[1] / v[2] for v in h) / len(classes)

    def run(self):
        # Time Complexity: O((n+k)*log(n))
        # Space Complexity: O(n)

        assert abs(self.maxAverageRatio([[1, 2], [3, 5], [2, 2]], 2) - 0.78333) < 1e-5
        assert abs(self.maxAverageRatio([[2, 4], [3, 9], [4, 5], [2, 10]], 4) - 0.53485) < 1e-5
