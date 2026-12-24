# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2342.Max%20Sum%20of%20a%20Pair%20With%20Equal%20Sum%20of%20Digits
from collections import defaultdict


class Solution:
    def maximumSum(self, nums: list[int]) -> int:
        d = defaultdict(int)
        ans = -1
        for v in nums:
            x, y = 0, v
            while y:
                x += y % 10
                y //= 10
            if x in d:
                ans = max(ans, d[x] + v)
            d[x] = max(d[x], v)
        return ans

    def run(self):
        # Time Complexity: O(nlog(M))
        # Space Complexity: O(D)

        assert self.maximumSum([18, 43, 36, 13, 7]) == 54
        assert self.maximumSum([10, 12, 19, 14]) == -1
