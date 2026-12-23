# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1981.Minimize%20the%20Difference%20Between%20Target%20and%20Chosen%20Elements


class Solution:
    def minimizeTheDifference(self, mat: list[list[int]], target: int) -> int:
        f = [True]
        for row in mat:
            mx = max(row)
            g = [False] * (len(f) + mx)
            for x in row:
                for j in range(x, len(f) + x):
                    g[j] |= f[j - x]
            f = g
        return min(abs(j - target) for j, ok in enumerate(f) if ok)

    def run(self):
        # Time Complexity: O(m^2n*C)
        # Space Complexity: O(m*C)

        assert self.minimizeTheDifference([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 13) == 0
        assert self.minimizeTheDifference([[1], [2], [3]], 100) == 94
        assert self.minimizeTheDifference([[1, 2, 9, 8, 7]], 6) == 1
