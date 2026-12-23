# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1887.Reduction%20Operations%20to%20Make%20the%20Array%20Elements%20Equal
from itertools import pairwise


class Solution:
    def reductionOperations(self, nums: list[int]) -> int:
        nums.sort()
        ans = cnt = 0
        for a, b in pairwise(nums):
            if a != b:
                cnt += 1
            ans += cnt
        return ans

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(log(n))

        assert self.reductionOperations([5, 1, 3]) == 3
        assert self.reductionOperations([1, 1, 1]) == 0
        assert self.reductionOperations([1, 1, 2, 2, 3]) == 4
