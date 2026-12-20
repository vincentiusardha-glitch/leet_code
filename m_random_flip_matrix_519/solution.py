# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0500-0599/0519.Random%20Flip%20Matrix
import random


class RandomizedSolution:
    def __init__(self, m: int, n: int):
        self.m = m
        self.n = n
        self.total = m * n
        self.mp = {}

    def flip(self) -> list[int]:
        self.total -= 1
        x = random.randint(0, self.total)
        idx = self.mp.get(x, x)
        self.mp[x] = self.mp.get(self.total, self.total)
        return [idx // self.n, idx % self.n]

    def reset(self) -> None:
        self.total = self.m * self.n
        self.mp.clear()


class Solution:

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(k)

        obj = RandomizedSolution(1,2)
        assert {tuple(obj.flip()), tuple(obj.flip())} == {(0,0),(0,1)}
        obj.reset()
        assert tuple(obj.flip()) in {(0,0),(0,1)}
