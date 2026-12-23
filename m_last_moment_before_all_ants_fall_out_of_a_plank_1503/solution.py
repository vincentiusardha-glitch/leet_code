# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1500-1599/1503.Last%20Moment%20Before%20All%20Ants%20Fall%20Out%20of%20a%20Plank


class Solution:
    def getLastMoment(self, n: int, left: list[int], right: list[int]) -> int:
        ans = 0
        for x in left:
            ans = max(ans, x)
        for x in right:
            ans = max(ans, n - x)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.getLastMoment(4, [4, 3], [0, 1]) == 4
        assert self.getLastMoment(7, [], [0, 1, 2, 3, 4, 5, 6, 7]) == 7
        assert self.getLastMoment(7, [0, 1, 2, 3, 4, 5, 6, 7], []) == 7
