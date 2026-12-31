# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4072.Maximum%20Alternating%20Subarray%20Sum%20With%20One%20Deletion
from math import inf


class Solution:
    def maxAlternatingSum(self, nums: list[int]) -> int:
        odd = even = removed_odd = removed_even = ans = -inf
        for x in nums:
            removed_odd, removed_even = max(odd, removed_even + x), max(even, removed_odd - x)
            odd, even = max(x, even + x), odd - x
            ans = max(ans, odd, even, removed_odd, removed_even)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.maxAlternatingSum([5, -5, 1]) == 11
        assert self.maxAlternatingSum([10, -5, -100]) == 110
        assert self.maxAlternatingSum([4, 7]) == 7
