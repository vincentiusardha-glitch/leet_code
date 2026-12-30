# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3100-3199/3133.Minimum%20Array%20End


class Solution:
    def minEnd(self, n: int, x: int) -> int:
        n -= 1
        ans = x
        for i in range(31):
            if x >> i & 1 ^ 1:
                ans |= (n & 1) << i
                n >>= 1
        ans |= n << 31
        return ans

    def run(self):
        # Time Complexity: O(logx)
        # Space Complexity: O(1)

        assert self.minEnd(3, 4) == 6
        assert self.minEnd(2, 7) == 15
