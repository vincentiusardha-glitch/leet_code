# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1753.Maximum%20Score%20From%20Removing%20Stones


class Solution:
    def maximumScore(self, a: int, b: int, c: int) -> int:
        s = sorted([a, b, c])
        ans = 0
        while s[1]:
            ans += 1
            s[1] -= 1
            s[2] -= 1
            s.sort()
        return ans

    def run(self):
        # Time Complexity: O(a+b+c)
        # Space Complexity: O(1)

        assert self.maximumScore(2, 4, 6) == 6
        assert self.maximumScore(4, 4, 6) == 7
        assert self.maximumScore(1, 8, 8) == 8
