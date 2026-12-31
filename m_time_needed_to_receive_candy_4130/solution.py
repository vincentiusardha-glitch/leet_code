# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4100-4199/4130.Time%20Needed%20to%20Receive%20Candy


class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        return 5 * min((numChildren + 8) // 8, (numAdults + numChildren + 12) // 12) - 5

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert self.candyDistribution(9, 15) == 5
        assert self.candyDistribution(6, 16) == 5
        assert self.candyDistribution(7, 3) == 0
