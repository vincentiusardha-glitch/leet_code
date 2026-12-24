# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2745.Construct%20the%20Longest%20New%20String


class Solution:
    def longestString(self, x: int, y: int, z: int) -> int:
        if x < y:
            return (x * 2 + z + 1) * 2
        if x > y:
            return (y * 2 + z + 1) * 2
        return (x + y + z) * 2

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert self.longestString(2, 5, 1) == 12
        assert self.longestString(3, 2, 2) == 14
