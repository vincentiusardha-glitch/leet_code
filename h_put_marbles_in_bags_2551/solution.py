# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2551.Put%20Marbles%20in%20Bags
from itertools import pairwise


class Solution:
    def putMarbles(self, weights: list[int], k: int) -> int:
        arr = sorted(a + b for a, b in pairwise(weights))
        return sum(arr[len(arr) - k + 1 :]) - sum(arr[: k - 1])

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.putMarbles([1, 3, 5, 1], 2) == 4
        assert self.putMarbles([1, 3], 2) == 0
