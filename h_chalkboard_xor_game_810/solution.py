from functools import reduce
from operator import xor


class Solution:
    def xorGame(self, nums: list[int]) -> bool:
        return len(nums) % 2 == 0 or reduce(xor, nums) == 0

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.xorGame([1, 1, 2]) == False
        assert self.xorGame([1, 1]) == True
        assert self.xorGame([1, 2]) == True
