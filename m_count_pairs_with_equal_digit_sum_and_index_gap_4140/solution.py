# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4100-4199/4140.Count%20Pairs%20With%20Equal%20Digit%20Sum%20and%20Index%20Gap
from collections import defaultdict
from bisect import bisect_left


class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        ans = 0
        g = defaultdict(list)
        for i, x in enumerate(nums):
            y = 0
            while x:
                y += x % 10
                x //= 10
            g[y].append(i)
            j = bisect_left(g[y], i - d + 1)
            ans += j
        return ans

    def run(self):
        # Time Complexity: O(n·d)
        # Space Complexity: O(n)

        assert self.countPairs([12, 21, 30, 3], 1) == 6
        assert self.countPairs([13, 23, 5, 31], 2) == 1
        assert self.countPairs([5], 1) == 0
