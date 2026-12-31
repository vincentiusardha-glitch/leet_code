# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4025.Minimize%20the%20Maximum%20Waiting%20Time%20at%20Synchronized%20Traffic%20Lights


class Solution:
    def minPenalty(self, period: int, lights: list[int], arrivalTime: list[int]) -> int:
        mx = max(lights)
        ans = 0
        for x in arrivalTime:
            r = x % period
            if r >= mx:
                ans = max(ans, period - r)
        return ans

    def run(self):
        # Time Complexity: O(n+m)
        # Space Complexity: O(1)

        assert self.minPenalty(8, [2, 3], [2, 5, 8, 11]) == 5
        assert self.minPenalty(10, [3, 6, 8], [4, 9, 15]) == 1
        assert self.minPenalty(5, [2], [2, 3, 4, 5, 6]) == 3
