# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2145.Count%20the%20Hidden%20Sequences


class Solution:
    def numberOfArrays(self, differences: list[int], lower: int, upper: int) -> int:
        x = mi = mx = 0
        for d in differences:
            x += d
            mi = min(mi, x)
            mx = max(mx, x)
        return max(upper - lower - (mx - mi) + 1, 0)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.numberOfArrays([1, -3, 4], 1, 6) == 2
        assert self.numberOfArrays([3, -4, 5, 1, -2], -4, 5) == 4
        assert self.numberOfArrays([4, -7, 2], 3, 6) == 0
