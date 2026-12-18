# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2141.Maximum%20Running%20Time%20of%20N%20Computers


class Solution:
    def maxRunTime(self, n: int, batteries: list[int]) -> int:
        l, r = 0, sum(batteries)
        while l < r:
            mid = (l + r + 1) >> 1
            if sum(min(x, mid) for x in batteries) >= n * mid:
                l = mid
            else:
                r = mid - 1
        return l

    def run(self):
        # Time Complexity: O(n* log V)
        # Space Complexity: O(1)

        assert self.maxRunTime(2, [3, 3, 3]) == 4
        assert self.maxRunTime(2, [1, 1, 1, 1]) == 2
