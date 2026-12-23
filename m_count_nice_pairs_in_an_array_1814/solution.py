# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1814.Count%20Nice%20Pairs%20in%20an%20Array
from collections import Counter


class Solution:
    def countNicePairs(self, nums: list[int]) -> int:
        def rev(x):
            y = 0
            while x:
                y = y * 10 + x % 10
                x //= 10
            return y

        cnt = Counter(x - rev(x) for x in nums)
        mod = 10**9 + 7
        return sum(v * (v - 1) // 2 for v in cnt.values()) % mod

    def run(self):
        # Time Complexity: O(nlog(M))
        # Space Complexity: O(n)

        assert self.countNicePairs([42, 11, 1, 97]) == 2
        assert self.countNicePairs([13, 10, 35, 24, 76]) == 4
