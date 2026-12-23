# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2028.Find%20Missing%20Observations


class Solution:
    def missingRolls(self, rolls: list[int], mean: int, n: int) -> list[int]:
        m = len(rolls)
        s = (n + m) * mean - sum(rolls)
        if s > n * 6 or s < n:
            return []
        ans = [s // n] * n
        for i in range(s % n):
            ans[i] += 1
        return ans

    def run(self):
        # Time Complexity: O(n+m)
        # Space Complexity: O(1)

        assert self.missingRolls([3, 2, 4, 3], 4, 2) == [6, 6]
        rolls = self.missingRolls([1, 5, 6], 3, 4)
        assert len(rolls) == 4 and sum(rolls) == 9 and all(1 <= x <= 6 for x in rolls)
        assert self.missingRolls([1, 2, 3, 4], 6, 4) == []
