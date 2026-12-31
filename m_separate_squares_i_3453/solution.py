# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3400-3499/3453.Separate%20Squares%20I


class Solution:
    def separateSquares(self, squares: list[list[int]]) -> float:
        def check(y1: float) -> bool:
            t = 0
            for _, y, l in squares:
                if y < y1:
                    t += l * min(y1 - y, l)
            return t >= s / 2

        s = sum(a[2] * a[2] for a in squares)
        l, r = 0, max(a[1] + a[2] for a in squares)
        eps = 1e-5
        while r - l > eps:
            mid = (l + r) / 2
            if check(mid):
                r = mid
            else:
                l = mid
        return r

    def run(self):
        # Time Complexity: O(nlog(M*U))
        # Space Complexity: O(1)

        assert abs(self.separateSquares([[0, 0, 1], [2, 2, 1]]) - 1.0) < 1e-5
        assert abs(self.separateSquares([[0, 0, 2], [1, 1, 1]]) - 1.16667) < 1e-5
