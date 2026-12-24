# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2438.Range%20Product%20Queries%20of%20Powers


class Solution:
    def productQueries(self, n: int, queries: list[list[int]]) -> list[int]:
        powers = []
        while n:
            x = n & -n
            powers.append(x)
            n -= x
        mod = 10**9 + 7
        ans = []
        for l, r in queries:
            x = 1
            for i in range(l, r + 1):
                x = x * powers[i] % mod
            ans.append(x)
        return ans

    def run(self):
        # Time Complexity: O(mlog(n))
        # Space Complexity: O(log(n))

        assert self.productQueries(15, [[0, 1], [2, 2], [0, 3]]) == [2, 4, 64]
        assert self.productQueries(2, [[0, 0]]) == [2]
