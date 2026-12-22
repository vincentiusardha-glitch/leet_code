# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1200-1299/1227.Airplane%20Seat%20Assignment%20Probability


class Solution:
    def nthPersonGetsNthSeat(self, n: int) -> float:
        return 1 if n == 1 else 0.5

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert abs(self.nthPersonGetsNthSeat(1) - 1.0) < 1e-5
        assert abs(self.nthPersonGetsNthSeat(2) - 0.5) < 1e-5
