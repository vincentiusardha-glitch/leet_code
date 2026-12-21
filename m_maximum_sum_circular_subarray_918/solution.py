# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0900-0999/0918.Maximum%20Sum%20Circular%20Subarray
from math import inf


class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        pmi, pmx = 0, -inf
        ans, s, smi = -inf, 0, inf
        for x in nums:
            s += x
            ans = max(ans, s - pmi)
            smi = min(smi, s - pmx)
            pmi = min(pmi, s)
            pmx = max(pmx, s)
        return max(ans, s - smi)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.maxSubarraySumCircular([1, -2, 3, -2]) == 3
        assert self.maxSubarraySumCircular([5, -3, 5]) == 10
        assert self.maxSubarraySumCircular([-3, -2, -3]) == -2
