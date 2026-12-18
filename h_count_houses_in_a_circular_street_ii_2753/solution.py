# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2753.Count%20Houses%20in%20a%20Circular%20Street%20II
from typing import Optional


# Definition for a street.
# class Street:
#     def closeDoor(self):
#         pass
#     def isDoorOpen(self):
#         pass
#     def moveRight(self):
#         pass
class Solution:
    def houseCount(self, street: Optional["Street"], k: int) -> int:
        while not street.isDoorOpen():
            street.moveRight()
        for i in range(1, k + 1):
            street.moveRight()
            if street.isDoorOpen():
                ans = i
                street.closeDoor()
        return ans

    def run(self):
        # Time Complexity: O(k)
        # Space Complexity: O(1)

        class Street:
            def __init__(self, doors: list[int]):
                self.doors = doors
                self.i = 0

            def moveRight(self) -> None:
                self.i = (self.i + 1) % len(self.doors)

            def isDoorOpen(self) -> bool:
                return bool(self.doors[self.i])

            def closeDoor(self) -> None:
                self.doors[self.i] = 0

        assert self.houseCount(Street([1, 1, 1, 1]), 10) == 4
        assert self.houseCount(Street([0, 1, 0, 0, 0]), 7) == 5
