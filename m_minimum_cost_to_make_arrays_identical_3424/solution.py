# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3400-3499/3424.Minimum%20Cost%20to%20Make%20Arrays%20Identical


class Solution:
    def minCost(self, arr: list[int], brr: list[int], k: int) -> int:
        c1 = sum(abs(a - b) for a, b in zip(arr, brr))
        arr.sort()
        brr.sort()
        c2 = k + sum(abs(a - b) for a, b in zip(arr, brr))
        return min(c1, c2)

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(log(n))

        assert self.minCost([-7, 9, 5], [7, -2, -5], 2) == 13
        assert self.minCost([2, 1], [2, 1], 0) == 0
