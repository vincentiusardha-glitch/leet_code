# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1658.Minimum%20Operations%20to%20Reduce%20X%20to%20Zero


class Solution:
    def minOperations(self, nums: list[int], x: int) -> int:
        s = sum(nums) - x
        vis = {0: -1}
        mx, t = -1, 0
        for i, v in enumerate(nums):
            t += v
            if t not in vis:
                vis[t] = i
            if t - s in vis:
                mx = max(mx, i - vis[t - s])
        return -1 if mx == -1 else len(nums) - mx

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minOperations([1, 1, 4, 2, 3], 5) == 2
        assert self.minOperations([5, 6, 7, 8, 9], 4) == -1
        assert self.minOperations([3, 2, 20, 1, 1, 3], 10) == 5
