# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3400-3499/3434.Maximum%20Frequency%20After%20Subarray%20Operation
from collections import Counter


class Solution:
    def maxFrequency(self, nums: list[int], k: int) -> int:
        count = gain = 0
        best = Counter()
        for x in nums:
            if x == k:
                count += 1
            else:
                best[x] = max(best[x], count) + 1
                gain = max(gain, best[x] - count)
        return count + gain

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.maxFrequency([1, 2, 3, 4, 5, 6], 1) == 2
        assert self.maxFrequency([10, 2, 3, 4, 5, 5, 4, 3, 2, 2], 10) == 4
