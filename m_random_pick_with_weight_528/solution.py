# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0500-0599/0528.Random%20Pick%20with%20Weight
import random


class RandomizedSolution:
    def __init__(self, w: list[int]):
        self.s = [0]
        for c in w:
            self.s.append(self.s[-1] + c)

    def pickIndex(self) -> int:
        x = random.randint(1, self.s[-1])
        left, right = 1, len(self.s) - 1
        while left < right:
            mid = (left + right) >> 1
            if self.s[mid] >= x:
                right = mid
            else:
                left = mid + 1
        return left - 1


class Solution:

    def run(self):
        # Time Complexity: O(n) initialization, O(log n) per pick
        # Space Complexity: O(n)

        assert RandomizedSolution([1]).pickIndex() == 0
