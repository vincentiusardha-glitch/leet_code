# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0300-0399/0372.Super%20Pow


class Solution:
    def superPow(self, a: int, b: list[int]) -> int:
        mod = 1337
        ans = 1
        for e in b[::-1]:
            ans = ans * pow(a, e, mod) % mod
            a = pow(a, 10, mod)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.superPow(2, [3]) == 8
        assert self.superPow(2, [1, 0]) == 1024
        assert self.superPow(1, [4, 3, 3, 8, 5, 2]) == 1
