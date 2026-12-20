# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0300-0399/0397.Integer%20Replacement


class Solution:
    def integerReplacement(self, n: int) -> int:
        ans = 0
        while n != 1:
            if (n & 1) == 0:
                n >>= 1
            elif n != 3 and (n & 3) == 3:
                n += 1
            else:
                n -= 1
            ans += 1
        return ans

    def run(self):
        # Time Complexity: O(log(n))
        # Space Complexity: O(log(n))

        assert self.integerReplacement(8) == 3
        assert self.integerReplacement(7) == 4
        assert self.integerReplacement(4) == 2
