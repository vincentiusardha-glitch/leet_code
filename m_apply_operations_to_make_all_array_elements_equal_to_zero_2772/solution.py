# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2772.Apply%20Operations%20to%20Make%20All%20Array%20Elements%20Equal%20to%20Zero


class Solution:
    def checkArray(self, nums: list[int], k: int) -> bool:
        n = len(nums)
        d = [0] * (n + 1)
        s = 0
        for i, x in enumerate(nums):
            s += d[i]
            x += s
            if x == 0:
                continue
            if x < 0 or i + k > n:
                return False
            s -= x
            d[i + k] += x
        return True

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.checkArray([2, 2, 3, 1, 1, 0], 3) == True
        assert self.checkArray([1, 3, 1, 1], 2) == False
