# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2044.Count%20Number%20of%20Maximum%20Bitwise-OR%20Subsets
from functools import reduce


class Solution:
    def countMaxOrSubsets(self, nums: list[int]) -> int:
        def dfs(i, t):
            nonlocal ans, mx
            if i == len(nums):
                if t == mx:
                    ans += 1
                return
            dfs(i + 1, t)
            dfs(i + 1, t | nums[i])

        ans = 0
        mx = reduce(lambda x, y: x | y, nums)
        dfs(0, 0)
        return ans

    def run(self):
        # Time Complexity: O(2^n)
        # Space Complexity: O(n)

        assert self.countMaxOrSubsets([3, 1]) == 2
        assert self.countMaxOrSubsets([2, 2, 2]) == 7
        assert self.countMaxOrSubsets([3, 2, 1, 5]) == 6
