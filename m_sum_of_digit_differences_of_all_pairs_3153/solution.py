# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3100-3199/3153.Sum%20of%20Digit%20Differences%20of%20All%20Pairs
from math import log10
from collections import Counter


class Solution:
    def sumDigitDifferences(self, nums: list[int]) -> int:
        n = len(nums)
        m = int(log10(nums[0])) + 1
        ans = 0
        for _ in range(m):
            cnt = Counter()
            for i, x in enumerate(nums):
                nums[i], y = divmod(x, 10)
                cnt[y] += 1
            ans += sum(v * (n - v) for v in cnt.values()) // 2
        return ans

    def run(self):
        # Time Complexity: O(nm)
        # Space Complexity: O(C)

        assert self.sumDigitDifferences([13, 23, 12]) == 4
        assert self.sumDigitDifferences([10, 10, 10, 10]) == 0
