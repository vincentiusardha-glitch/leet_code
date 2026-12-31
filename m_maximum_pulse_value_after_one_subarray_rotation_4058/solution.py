# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4058.Maximum%20Pulse%20Value%20After%20One%20Subarray%20Rotation
from math import inf


class Solution:
    def maxValue(self, nums: list[int]) -> int:
        prefix = gain = 0
        best = [-inf, -inf]
        for i, x in enumerate(nums):
            signed = x if i % 2 == 0 else -x
            # Rotating flips the signs after the left endpoint.
            best[0] = max(best[0], 2 * prefix + signed + x)
            best[1] = max(best[1], 2 * prefix + signed - x)
            prefix += signed
            gain = max(gain, best[i % 2] - 2 * prefix)
        return prefix + gain

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.maxValue([1, 5, 2]) == 6
        assert self.maxValue([6, 4, 3]) == 7
        assert self.maxValue([9, 7]) == 2
