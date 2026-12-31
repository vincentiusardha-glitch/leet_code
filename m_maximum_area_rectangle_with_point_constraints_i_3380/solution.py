# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3300-3399/3380.Maximum%20Area%20Rectangle%20With%20Point%20Constraints%20I


class Solution:
    def maxRectangleArea(self, points: list[list[int]]) -> int:
        def check(x1: int, y1: int, x2: int, y2: int) -> bool:
            cnt = 0
            for x, y in points:
                if x < x1 or x > x2 or y < y1 or y > y2:
                    continue
                if (x == x1 or x == x2) and (y == y1 or y == y2):
                    cnt += 1
                    continue
                return False
            return cnt == 4

        ans = -1
        for i, (x1, y1) in enumerate(points):
            for x2, y2 in points[:i]:
                x3, y3 = min(x1, x2), min(y1, y2)
                x4, y4 = max(x1, x2), max(y1, y2)
                if check(x3, y3, x4, y4):
                    ans = max(ans, (x4 - x3) * (y4 - y3))
        return ans

    def run(self):
        # Time Complexity: O(n^3)
        # Space Complexity: O(1)

        assert self.maxRectangleArea([[1, 1], [1, 3], [3, 1], [3, 3]]) == 4
        assert self.maxRectangleArea([[1, 1], [1, 3], [3, 1], [3, 3], [2, 2]]) == -1
        assert self.maxRectangleArea([[1, 1], [1, 3], [3, 1], [3, 3], [1, 2], [3, 2]]) == 2
