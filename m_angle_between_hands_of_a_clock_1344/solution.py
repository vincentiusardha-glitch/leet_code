# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1344.Angle%20Between%20Hands%20of%20a%20Clock


class Solution:
    def angleClock(self, hour: int, minutes: int) -> float:
        h = 30 * hour + 0.5 * minutes
        m = 6 * minutes
        diff = abs(h - m)
        return min(diff, 360 - diff)

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert self.angleClock(12, 30) == 165
        assert self.angleClock(3, 30) == 75
        assert abs(self.angleClock(3, 15) - 7.5) < 1e-5
