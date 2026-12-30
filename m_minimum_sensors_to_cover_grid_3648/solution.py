# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3600-3699/3648.Minimum%20Sensors%20to%20Cover%20Grid


class Solution:
    def minSensors(self, n: int, m: int, k: int) -> int:
        side = 2 * k + 1
        return ((n + side - 1) // side) * ((m + side - 1) // side)

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert self.minSensors(5, 5, 1) == 4
        assert self.minSensors(2, 2, 2) == 1
