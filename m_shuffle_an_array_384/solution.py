# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0300-0399/0384.Shuffle%20an%20Array
import random


class RandomizedSolution:
    def __init__(self, nums: list[int]):
        self.nums = nums
        self.original = nums.copy()

    def reset(self) -> list[int]:
        self.nums = self.original.copy()
        return self.nums

    def shuffle(self) -> list[int]:
        for i in range(len(self.nums)):
            j = random.randrange(i, len(self.nums))
            self.nums[i], self.nums[j] = self.nums[j], self.nums[i]
        return self.nums


class Solution:

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        obj = RandomizedSolution([1,2,3])
        assert sorted(obj.shuffle()) == [1,2,3]
        assert obj.reset() == [1,2,3]
