# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1954.Minimum%20Garden%20Perimeter%20to%20Collect%20Enough%20Apples


class Solution:
    def minimumPerimeter(self, neededApples: int) -> int:
        x = 1
        while 2 * x * (x + 1) * (2 * x + 1) < neededApples:
            x += 1
        return x * 8

    def run(self):
        # Time Complexity: O(M^(1/3))
        # Space Complexity: O(1)

        assert self.minimumPerimeter(1) == 8
        assert self.minimumPerimeter(13) == 16
        assert self.minimumPerimeter(1000000000) == 5040
