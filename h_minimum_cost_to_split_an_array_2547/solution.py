# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2547.Minimum%20Cost%20to%20Split%20an%20Array
from math import inf
from collections import Counter
from functools import cache


class Solution:
    def minCost(self, nums: list[int], k: int) -> int:
        @cache
        def dfs(i):
            if i >= n:
                return 0
            cnt = Counter()
            one = 0
            ans = inf
            for j in range(i, n):
                cnt[nums[j]] += 1
                if cnt[nums[j]] == 1:
                    one += 1
                elif cnt[nums[j]] == 2:
                    one -= 1
                ans = min(ans, k + j - i + 1 - one + dfs(j + 1))
            return ans

        n = len(nums)
        return dfs(0)

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.minCost([1, 2, 1, 2, 1, 3, 3], 2) == 8
        assert self.minCost([1, 2, 1, 2, 1], 2) == 6
        assert self.minCost([1, 2, 1, 2, 1], 5) == 10
