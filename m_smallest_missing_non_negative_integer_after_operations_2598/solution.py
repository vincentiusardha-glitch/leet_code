# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2598.Smallest%20Missing%20Non-negative%20Integer%20After%20Operations
from collections import Counter


class Solution:
    def findSmallestInteger(self, nums: list[int], value: int) -> int:
        cnt = Counter(x % value for x in nums)
        for i in range(len(nums) + 1):
            if cnt[i % value] == 0:
                return i
            cnt[i % value] -= 1

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(value)

        assert self.findSmallestInteger([1, -10, 7, 13, 6, 8], 5) == 4
        assert self.findSmallestInteger([1, -10, 7, 13, 6, 8], 7) == 2
