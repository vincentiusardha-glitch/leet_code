# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1017.Convert%20to%20Base%20-2


class Solution:
    def baseNeg2(self, n: int) -> str:
        k = 1
        ans = []
        while n:
            if n % 2:
                ans.append('1')
                n -= k
            else:
                ans.append('0')
            n //= 2
            k *= -1
        return ''.join(ans[::-1]) or '0'

    def run(self):
        # Time Complexity: O(log(n+1))
        # Space Complexity: O(log(n+1))

        assert self.baseNeg2(2) == '110'
        assert self.baseNeg2(3) == '111'
        assert self.baseNeg2(4) == '100'
