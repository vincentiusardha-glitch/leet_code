# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2900-2999/2975.Maximum%20Square%20Area%20by%20Removing%20Fences%20From%20a%20Field
from itertools import combinations
from typing import Set


class Solution:
    def maximizeSquareArea(
        self, m: int, n: int, hFences: list[int], vFences: list[int]
    ) -> int:
        def f(nums: list[int], k: int) -> Set[int]:
            nums.extend([1, k])
            nums.sort()
            return {b - a for a, b in combinations(nums, 2)}

        mod = 10**9 + 7
        hs = f(hFences, m)
        vs = f(vFences, n)
        ans = max(hs & vs, default=0)
        return ans**2 % mod if ans else -1

    def run(self):
        # Time Complexity: O(h^2+v^2)
        # Space Complexity: O(h^2+v^2)

        assert self.maximizeSquareArea(4, 3, [2, 3], [2]) == 4
        assert self.maximizeSquareArea(6, 7, [2], [4]) == -1
