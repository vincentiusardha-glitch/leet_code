# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3100-3199/3180.Maximum%20Total%20Reward%20Using%20Operations%20I
from functools import cache
from bisect import bisect_right


class Solution:
    def maxTotalReward(self, rewardValues: list[int]) -> int:
        @cache
        def dfs(x: int) -> int:
            i = bisect_right(rewardValues, x)
            ans = 0
            for v in rewardValues[i:]:
                ans = max(ans, v + dfs(x + v))
            return ans

        rewardValues.sort()
        return dfs(0)

    def run(self):
        # Time Complexity: O(n(log(n)+M))
        # Space Complexity: O(M)

        assert self.maxTotalReward([1, 1, 3, 3]) == 4
        assert self.maxTotalReward([1, 6, 4, 3, 2]) == 11
