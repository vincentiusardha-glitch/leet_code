# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1726.Tuple%20with%20Same%20Product
from collections import defaultdict


class Solution:
    def tupleSameProduct(self, nums: list[int]) -> int:
        cnt = defaultdict(int)
        for i in range(1, len(nums)):
            for j in range(i):
                x = nums[i] * nums[j]
                cnt[x] += 1
        return sum(v * (v - 1) // 2 for v in cnt.values()) << 3

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n^2)

        assert self.tupleSameProduct([2, 3, 4, 6]) == 8
        assert self.tupleSameProduct([1, 2, 4, 5, 10]) == 16
