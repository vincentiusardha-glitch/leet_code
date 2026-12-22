# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0700-0799/0789.Escape%20The%20Ghosts


class Solution:
    def escapeGhosts(self, ghosts: list[list[int]], target: list[int]) -> bool:
        tx, ty = target
        return all(abs(tx - x) + abs(ty - y) > abs(tx) + abs(ty) for x, y in ghosts)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.escapeGhosts([[1, 0], [0, 3]], [0, 1]) == True
        assert self.escapeGhosts([[1, 0]], [2, 0]) == False
        assert self.escapeGhosts([[2, 0]], [1, 0]) == False
