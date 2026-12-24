# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2211.Count%20Collisions%20on%20a%20Road


class Solution:
    def countCollisions(self, directions: str) -> int:
        s = directions.lstrip("L").rstrip("R")
        return len(s) - s.count("S")

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.countCollisions('RLRSLL') == 5
        assert self.countCollisions('LLRR') == 0
