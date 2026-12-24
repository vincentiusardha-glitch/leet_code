# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2800-2899/2808.Minimum%20Seconds%20to%20Equalize%20a%20Circular%20Array
from math import inf
from collections import defaultdict
from itertools import pairwise


class Solution:
    def minimumSeconds(self, nums: list[int]) -> int:
        d = defaultdict(list)
        for i, x in enumerate(nums):
            d[x].append(i)
        ans = inf
        n = len(nums)
        for idx in d.values():
            t = idx[0] + n - idx[-1]
            for i, j in pairwise(idx):
                t = max(t, j - i)
            ans = min(ans, t // 2)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minimumSeconds([1, 2, 1, 2]) == 1
        assert self.minimumSeconds([2, 1, 3, 3, 2]) == 2
        assert self.minimumSeconds([5, 5, 5, 5]) == 0
