# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0800-0899/0813.Largest%20Sum%20of%20Averages
from functools import cache
from itertools import accumulate


class Solution:
    def largestSumOfAverages(self, nums: list[int], k: int) -> float:
        @cache
        def dfs(i: int, k: int) -> float:
            if i == n:
                return 0
            if k == 1:
                return (s[n] - s[i]) / (n - i)
            ans = 0
            for j in range(i + 1, n):
                ans = max(ans, (s[j] - s[i]) / (j - i) + dfs(j, k - 1))
            return ans

        n = len(nums)
        s = list(accumulate(nums, initial=0))
        return dfs(0, k)

    def run(self):
        # Time Complexity: O(k*n^2)
        # Space Complexity: O(k*n)

        assert abs(self.largestSumOfAverages([9, 1, 2, 3, 9], 3) - 20.0) < 1e-5
        assert abs(self.largestSumOfAverages([1, 2, 3, 4, 5, 6, 7], 4) - 20.5) < 1e-5
