# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1712.Ways%20to%20Split%20Array%20Into%20Three%20Subarrays
from itertools import accumulate
from bisect import bisect_left, bisect_right


class Solution:
    def waysToSplit(self, nums: list[int]) -> int:
        mod = 10**9 + 7
        s = list(accumulate(nums))
        ans, n = 0, len(nums)
        for i in range(n - 2):
            j = bisect_left(s, s[i] << 1, i + 1, n - 1)
            k = bisect_right(s, (s[-1] + s[i]) >> 1, j, n - 1)
            ans += k - j
        return ans % mod

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        assert self.waysToSplit([1, 1, 1]) == 1
        assert self.waysToSplit([1, 2, 2, 2, 5, 0]) == 3
        assert self.waysToSplit([3, 2, 1]) == 0
