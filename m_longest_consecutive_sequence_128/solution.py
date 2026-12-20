# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0100-0199/0128.Longest%20Consecutive%20Sequence
from collections import defaultdict


class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        s = set(nums)
        ans = 0
        d = defaultdict(int)
        for x in nums:
            y = x
            while y in s:
                s.remove(y)
                y += 1
            d[x] = d[y] + y - x
            ans = max(ans, d[x])
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.longestConsecutive([100, 4, 200, 1, 3, 2]) == 4
        assert self.longestConsecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
        assert self.longestConsecutive([1, 0, 1, 2]) == 3
