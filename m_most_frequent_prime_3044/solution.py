# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3000-3099/3044.Most%20Frequent%20Prime
from math import isqrt
from collections import Counter


class Solution:
    def mostFrequentPrime(self, mat: list[list[int]]) -> int:
        def is_prime(x: int) -> int:
            return all(x % i != 0 for i in range(2, isqrt(x) + 1))

        m, n = len(mat), len(mat[0])
        cnt = Counter()
        for i in range(m):
            for j in range(n):
                for a in range(-1, 2):
                    for b in range(-1, 2):
                        if a == 0 and b == 0:
                            continue
                        x, y, v = i + a, j + b, mat[i][j]
                        while 0 <= x < m and 0 <= y < n:
                            v = v * 10 + mat[x][y]
                            if is_prime(v):
                                cnt[v] += 1
                            x, y = x + a, y + b
        ans, mx = -1, 0
        for v, x in cnt.items():
            if mx < x:
                mx = x
                ans = v
            elif mx == x:
                ans = max(ans, v)
        return ans

    def run(self):
        # Time Complexity: O(mnmax(m,n){10}^{frac{max(m,n)}{2}})
        # Space Complexity: O(mnmax(m,n))

        assert self.mostFrequentPrime([[1, 1], [9, 9], [1, 1]]) == 19
        assert self.mostFrequentPrime([[7]]) == -1
        assert self.mostFrequentPrime([[9, 7, 8], [4, 6, 5], [2, 8, 6]]) == 97
