# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3300-3399/3309.Maximum%20Possible%20Number%20by%20Binary%20Concatenation
from itertools import permutations


class Solution:
    def maxGoodNumber(self, nums: list[int]) -> int:
        ans = 0
        for arr in permutations(nums):
            num = int("".join(bin(i)[2:] for i in arr), 2)
            ans = max(ans, num)
        return ans

    def run(self):
        # Time Complexity: O(log(M))
        # Space Complexity: O(1)

        assert self.maxGoodNumber([1, 2, 3]) == 30
        assert self.maxGoodNumber([2, 8, 16]) == 1296
