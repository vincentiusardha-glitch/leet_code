# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1701.Average%20Waiting%20Time


class Solution:
    def averageWaitingTime(self, customers: list[list[int]]) -> float:
        tot = t = 0
        for a, b in customers:
            t = max(t, a) + b
            tot += t - a
        return tot / len(customers)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert abs(self.averageWaitingTime([[1, 2], [2, 5], [4, 3]]) - 5.0) < 1e-5
        assert abs(self.averageWaitingTime([[5, 2], [5, 4], [10, 3], [20, 1]]) - 3.25) < 1e-5
