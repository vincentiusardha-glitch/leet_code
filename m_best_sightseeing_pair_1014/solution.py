# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1014.Best%20Sightseeing%20Pair


class Solution:
    def maxScoreSightseeingPair(self, values: list[int]) -> int:
        ans = mx = 0
        for j, x in enumerate(values):
            ans = max(ans, mx + x - j)
            mx = max(mx, x + j)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.maxScoreSightseeingPair([8, 1, 5, 2, 6]) == 11
        assert self.maxScoreSightseeingPair([1, 2]) == 2
