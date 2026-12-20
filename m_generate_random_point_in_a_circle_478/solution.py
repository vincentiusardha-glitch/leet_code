# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0400-0499/0478.Generate%20Random%20Point%20in%20a%20Circle
import random
import math


class RandomizedSolution:
    def __init__(self, radius: float, x_center: float, y_center: float):
        self.radius = radius
        self.x_center = x_center
        self.y_center = y_center

    def randPoint(self) -> list[float]:
        length = math.sqrt(random.uniform(0, self.radius**2))
        degree = random.uniform(0, 1) * 2 * math.pi
        x = self.x_center + length * math.cos(degree)
        y = self.y_center + length * math.sin(degree)
        return [x, y]


class Solution:

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        obj = RandomizedSolution(2.0, 1.0, -1.0)
        assert all((x-1)**2 + (y+1)**2 <= 4.000001 for x,y in (obj.randPoint() for _ in range(50)))
