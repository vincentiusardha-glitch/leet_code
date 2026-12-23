# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2195.Append%20K%20Integers%20With%20Minimal%20Sum
from itertools import pairwise


class Solution:
    def minimalKSum(self, nums: list[int], k: int) -> int:
        nums.extend([0, 2 * 10**9])
        nums.sort()
        ans = 0
        for a, b in pairwise(nums):
            m = max(0, min(k, b - a - 1))
            ans += (a + 1 + a + m) * m // 2
            k -= m
        return ans

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(log(n))

        assert self.minimalKSum([1, 4, 25, 10, 25], 2) == 5
        assert self.minimalKSum([5, 6], 6) == 25
