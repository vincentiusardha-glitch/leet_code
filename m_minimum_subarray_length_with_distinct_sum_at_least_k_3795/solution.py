# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3795.Minimum%20Subarray%20Length%20With%20Distinct%20Sum%20At%20Least%20K
from collections import defaultdict


class Solution:
    def minLength(self, nums: list[int], k: int) -> int:
        cnt = defaultdict(int)
        n = len(nums)
        ans = n + 1
        s = l = 0
        for r, x in enumerate(nums):
            cnt[x] += 1
            if cnt[x] == 1:
                s += x
            while s >= k:
                ans = min(ans, r - l + 1)
                cnt[nums[l]] -= 1
                if cnt[nums[l]] == 0:
                    s -= nums[l]
                l += 1
        return -1 if ans > n else ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minLength([2, 2, 3, 1], 4) == 2
        assert self.minLength([3, 2, 3, 4], 5) == 2
        assert self.minLength([5, 5, 4], 5) == 1
