# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3300-3399/3371.Identify%20the%20Largest%20Outlier%20in%20an%20Array
from math import inf
from collections import Counter


class Solution:
    def getLargestOutlier(self, nums: list[int]) -> int:
        s = sum(nums)
        cnt = Counter(nums)
        ans = -inf
        for x, v in cnt.items():
            t = s - x
            if t % 2 or cnt[t // 2] == 0:
                continue
            if x != t // 2 or v > 1:
                ans = max(ans, x)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.getLargestOutlier([2, 3, 5, 10]) == 10
        assert self.getLargestOutlier([-2, -1, -3, -6, 4]) == 4
        assert self.getLargestOutlier([1, 1, 1, 1, 1, 5, 5]) == 5
