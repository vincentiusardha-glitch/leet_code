class Solution:
    def cherryPickup(self, grid: list[list[int]]) -> int:
        n = len(grid)
        # Reverse the return path so both walkers take the same number of steps.
        dp = {(0, 0): grid[0][0]}
        for step in range(1, 2 * n - 1):
            following = {}
            valid = [
                i
                for i in range(max(0, step - n + 1), min(step + 1, n))
                if grid[i][step - i] >= 0
            ]
            for i in valid:
                for j in valid:
                    best = max(
                        dp.get((a, b), -1) for a in (i, i - 1) for b in (j, j - 1)
                    )
                    if best >= 0:
                        following[i, j] = (
                            best
                            + grid[i][step - i]
                            + (grid[j][step - j] if i != j else 0)
                        )
            dp = following
        return max(0, dp.get((n - 1, n - 1), 0))

    def run(self):
        # Time Complexity: O(n^3)
        # Space Complexity: O(n^2)

        assert self.cherryPickup([[0, 1, -1], [1, 0, -1], [1, 1, 1]]) == 5
        assert self.cherryPickup([[1, -1], [-1, 1]]) == 0
        assert self.cherryPickup([[1]]) == 1
