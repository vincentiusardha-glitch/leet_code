# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3400-3499/3469.Find%20Minimum%20Cost%20to%20Remove%20Array%20Elements
from math import inf


class Solution:
    def minCost(self, nums: list[int]) -> int:
        dp = {nums[0]: 0}
        for i in range(1, len(nums) - 1, 2):
            a, b = nums[i:i + 2]
            nxt = {x: v + max(a, b) for x, v in dp.items()}
            for x, y in ((a, b), (b, a)):
                nxt[x] = min(nxt.get(x, inf), min(v + max(t, y) for t, v in dp.items()))
            dp = nxt
        last = nums[-1] if len(nums) % 2 == 0 else 0
        return min(v + max(t, last) for t, v in dp.items())

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.minCost([6, 2, 8, 4]) == 12
        assert self.minCost([2, 1, 3, 3]) == 5
