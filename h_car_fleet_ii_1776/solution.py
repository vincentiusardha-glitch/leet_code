# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1776.Car%20Fleet%20II


class Solution:
    def getCollisionTimes(self, cars: list[list[int]]) -> list[float]:
        stk = []
        n = len(cars)
        ans = [-1] * n
        for i in range(n - 1, -1, -1):
            while stk:
                j = stk[-1]
                if cars[i][1] > cars[j][1]:
                    t = (cars[j][0] - cars[i][0]) / (cars[i][1] - cars[j][1])
                    if ans[j] == -1 or t <= ans[j]:
                        ans[i] = t
                        break
                stk.pop()
            stk.append(i)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.getCollisionTimes([[1, 2], [2, 1], [4, 3], [7, 2]]) == [
            1.0,
            -1.0,
            3.0,
            -1.0,
        ]
        assert self.getCollisionTimes([[3, 4], [5, 4], [6, 3], [9, 1]]) == [
            2.0,
            1.0,
            1.5,
            -1.0,
        ]
