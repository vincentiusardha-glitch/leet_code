# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3871.Count%20Commas%20in%20Range%20II


class Solution:
    def countCommas(self, n: int) -> int:
        ans = 0
        x = 1000
        while x <= n:
            ans += n - x + 1
            x *= 1000
        return ans

    def run(self):
        # Time Complexity: O(log(n))
        # Space Complexity: O(1)

        assert self.countCommas(1002) == 3
        assert self.countCommas(998) == 0
