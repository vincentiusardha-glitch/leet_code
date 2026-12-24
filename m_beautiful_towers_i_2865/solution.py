# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2800-2899/2865.Beautiful%20Towers%20I


class Solution:
    def maximumSumOfHeights(self, maxHeights: list[int]) -> int:
        ans, n = 0, len(maxHeights)
        for i, x in enumerate(maxHeights):
            y = t = x
            for j in range(i - 1, -1, -1):
                y = min(y, maxHeights[j])
                t += y
            y = x
            for j in range(i + 1, n):
                y = min(y, maxHeights[j])
                t += y
            ans = max(ans, t)
        return ans

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(1)

        assert self.maximumSumOfHeights([5, 3, 4, 1, 1]) == 13
        assert self.maximumSumOfHeights([6, 5, 3, 9, 2, 7]) == 22
        assert self.maximumSumOfHeights([3, 2, 5, 5, 2, 3]) == 18
