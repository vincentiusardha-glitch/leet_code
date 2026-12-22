# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1395.Count%20Number%20of%20Teams


class Solution:
    def numTeams(self, rating: list[int]) -> int:
        ans, n = 0, len(rating)
        for i, b in enumerate(rating):
            l = sum(a < b for a in rating[:i])
            r = sum(c > b for c in rating[i + 1 :])
            ans += l * r
            ans += (i - l) * (n - i - 1 - r)
        return ans

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(1)

        assert self.numTeams([2, 5, 3, 4, 1]) == 3
        assert self.numTeams([2, 1, 3]) == 0
        assert self.numTeams([1, 2, 3, 4]) == 4
