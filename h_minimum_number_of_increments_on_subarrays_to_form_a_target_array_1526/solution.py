# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1500-1599/1526.Minimum%20Number%20of%20Increments%20on%20Subarrays%20to%20Form%20a%20Target%20Array
from itertools import pairwise


class Solution:
    def minNumberOperations(self, target: list[int]) -> int:
        return target[0] + sum(max(0, b - a) for a, b in pairwise(target))

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minNumberOperations([1, 2, 3, 2, 1]) == 3
        assert self.minNumberOperations([3, 1, 1, 2]) == 4
        assert self.minNumberOperations([3, 1, 5, 4, 2]) == 7
