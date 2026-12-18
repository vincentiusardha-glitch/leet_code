# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1665.Minimum%20Initial%20Energy%20to%20Finish%20Tasks


class Solution:
    def minimumEffort(self, tasks: list[list[int]]) -> int:
        ans = cur = 0
        for a, m in sorted(tasks, key=lambda x: x[0] - x[1]):
            if cur < m:
                ans += m - cur
                cur = m
            cur -= a
        return ans

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.minimumEffort([[1, 2], [2, 4], [4, 8]]) == 8
        assert self.minimumEffort([[1, 3], [2, 4], [10, 11], [10, 12], [8, 9]]) == 32
        assert (
            self.minimumEffort([[1, 7], [2, 8], [3, 9], [4, 10], [5, 11], [6, 12]])
            == 27
        )
