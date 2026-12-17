class Solution:
    def minDayskVariants(self, points: list[list[int]], k: int) -> int:
        rotated = [(x + y, x - y) for x, y in points]

        def feasible(d: int) -> bool:
            for parity in (0, 1):
                for a, _ in rotated:
                    u = a - d + ((a - d - parity) & 1)
                    ends = sorted(b for x, b in rotated if abs(x - u) <= d)
                    for i in range(k - 1, len(ends)):
                        v = ends[i] - d
                        if v + ((v - parity) & 1) <= ends[i - k + 1] + d:
                            return True
            return False

        lo, hi = 0, max(abs(x) + abs(y) for x, y in points)
        while lo < hi:
            mid = (lo + hi) // 2
            if feasible(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo

    def run(self):
        # Time Complexity: O(n^2* log V* log n)
        # Space Complexity: O(n)

        assert self.minDayskVariants([[1, 1], [6, 1]], 2) == 3
        assert self.minDayskVariants([[3, 3], [1, 2], [9, 2]], 2) == 2
        assert self.minDayskVariants([[3, 3], [1, 2], [9, 2]], 3) == 4
