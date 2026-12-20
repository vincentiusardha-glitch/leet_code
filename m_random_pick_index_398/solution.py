# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0300-0399/0398.Random%20Pick%20Index
import random


class RandomizedSolution:
    def __init__(self, nums: list[int]):
        self.indices: dict[int, list[int]] = {}
        for index, value in enumerate(nums):
            self.indices.setdefault(value, []).append(index)

    def pick(self, target: int) -> int:
        return random.choice(self.indices[target])


class Solution:
    def run(self):
        # Time Complexity: O(n) initialization, O(1) per pick on average
        # Space Complexity: O(n)

        obj = RandomizedSolution([1, 2, 3, 3])
        assert obj.pick(3) in (2, 3) and obj.pick(1) == 0
        large = RandomizedSolution([7] * 20000 + [8])
        assert all(large.pick(8) == 20000 for _ in range(10000))
