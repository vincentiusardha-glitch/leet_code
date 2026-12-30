# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3100-3199/3101.Count%20Alternating%20Subarrays
from itertools import pairwise


class Solution:
    def countAlternatingSubarrays(self, nums: list[int]) -> int:
        ans = s = 1
        for a, b in pairwise(nums):
            s = s + 1 if a != b else 1
            ans += s
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.countAlternatingSubarrays([0, 1, 1, 1]) == 5
        assert self.countAlternatingSubarrays([1, 0, 1, 0]) == 10
