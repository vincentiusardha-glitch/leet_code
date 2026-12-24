# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2249.Count%20Lattice%20Points%20Inside%20a%20Circle


class Solution:
    def countLatticePoints(self, circles: list[list[int]]) -> int:
        ans = 0
        mx = max(x + r for x, _, r in circles)
        my = max(y + r for _, y, r in circles)
        for i in range(mx + 1):
            for j in range(my + 1):
                for x, y, r in circles:
                    dx, dy = i - x, j - y
                    if dx * dx + dy * dy <= r * r:
                        ans += 1
                        break
        return ans

    def run(self):
        # Time Complexity: O(n*X*Y)
        # Space Complexity: O(1)

        assert self.countLatticePoints([[2, 2, 1]]) == 5
        assert self.countLatticePoints([[2, 2, 2], [3, 4, 1]]) == 16
