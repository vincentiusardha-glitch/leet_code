# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0800-0899/0874.Walking%20Robot%20Simulation


class Solution:
    def robotSim(self, commands: list[int], obstacles: list[list[int]]) -> int:
        dirs = (0, 1, 0, -1, 0)
        s = {(x, y) for x, y in obstacles}
        ans = k = 0
        x = y = 0
        for c in commands:
            if c == -2:
                k = (k + 3) % 4
            elif c == -1:
                k = (k + 1) % 4
            else:
                for _ in range(c):
                    nx, ny = x + dirs[k], y + dirs[k + 1]
                    if (nx, ny) in s:
                        break
                    x, y = nx, ny
                    ans = max(ans, x * x + y * y)
        return ans

    def run(self):
        # Time Complexity: O(n+m)
        # Space Complexity: O(m)

        assert self.robotSim([4, -1, 3], []) == 25
        assert self.robotSim([4, -1, 4, -2, 4], [[2, 4]]) == 65
        assert self.robotSim([6, -1, -1, 6], [[0, 0]]) == 36
