# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1500-1599/1515.Best%20Position%20for%20a%20Service%20Centre
from math import sqrt


class Solution:
    def getMinDistSum(self, positions: list[list[int]]) -> float:
        n = len(positions)
        x = y = 0
        for x1, y1 in positions:
            x += x1
            y += y1
        x, y = x / n, y / n
        decay = 0.999
        eps = 1e-6
        alpha = 0.5
        while 1:
            grad_x = grad_y = 0
            dist = 0
            for x1, y1 in positions:
                a = x - x1
                b = y - y1
                c = sqrt(a * a + b * b)
                grad_x += a / (c + 1e-8)
                grad_y += b / (c + 1e-8)
                dist += c
            dx = grad_x * alpha
            dy = grad_y * alpha
            x -= dx
            y -= dy
            alpha *= decay
            if abs(dx) <= eps and abs(dy) <= eps:
                return dist

    def run(self):
        # Time Complexity: O(n*i)
        # Space Complexity: O(1)

        assert abs(self.getMinDistSum([[0, 1], [1, 0], [1, 2], [2, 1]]) - 4.0) < 1e-5
        assert abs(self.getMinDistSum([[1, 1], [3, 3]]) - 2.82843) < 1e-5
