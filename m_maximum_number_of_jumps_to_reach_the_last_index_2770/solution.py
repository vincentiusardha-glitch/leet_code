# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2770.Maximum%20Number%20of%20Jumps%20to%20Reach%20the%20Last%20Index
from math import inf
from functools import cache


class Solution:
    def maximumJumps(self, nums: list[int], target: int) -> int:
        @cache
        def dfs(i: int) -> int:
            if i == n - 1:
                return 0
            ans = -inf
            for j in range(i + 1, n):
                if abs(nums[i] - nums[j]) <= target:
                    ans = max(ans, 1 + dfs(j))
            return ans

        n = len(nums)
        ans = dfs(0)
        return -1 if ans < 0 else ans

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.maximumJumps([1, 3, 6, 4, 1, 2], 2) == 3
        assert self.maximumJumps([1, 3, 6, 4, 1, 2], 3) == 5
        assert self.maximumJumps([1, 3, 6, 4, 1, 2], 0) == -1
