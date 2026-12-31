# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3968.Maximum%20Manhattan%20Distance%20After%20All%20Moves


class Solution:
    def maxDistance(self, moves: str) -> int:
        x = y = z = 0
        for c in moves:
            if c == "U":
                x -= 1
            elif c == "D":
                x += 1
            elif c == "L":
                y -= 1
            elif c == "R":
                y += 1
            else:
                z += 1
        return abs(x) + abs(y) + z

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.maxDistance('L_D_') == 4
        assert self.maxDistance('U_R') == 3
