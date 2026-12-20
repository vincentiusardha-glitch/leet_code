# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0200-0299/0204.Count%20Primes


class Solution:
    def countPrimes(self, n: int) -> int:
        primes = [True] * n
        ans = 0
        for i in range(2, n):
            if primes[i]:
                ans += 1
                for j in range(i + i, n, i):
                    primes[j] = False
        return ans

    def run(self):
        # Time Complexity: O(n*log(log(n)))
        # Space Complexity: O(n)

        assert self.countPrimes(10) == 4
        assert self.countPrimes(0) == 0
        assert self.countPrimes(1) == 0
