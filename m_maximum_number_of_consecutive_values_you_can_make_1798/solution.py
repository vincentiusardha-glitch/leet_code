# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1798.Maximum%20Number%20of%20Consecutive%20Values%20You%20Can%20Make


class Solution:
    def getMaximumConsecutive(self, coins: list[int]) -> int:
        ans = 1
        for v in sorted(coins):
            if v > ans:
                break
            ans += v
        return ans

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(log(n))

        assert self.getMaximumConsecutive([1, 3]) == 2
        assert self.getMaximumConsecutive([1, 1, 1, 4]) == 8
        assert self.getMaximumConsecutive([1, 4, 10, 3, 1]) == 20
