# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2761.Prime%20Pairs%20With%20Target%20Sum


class Solution:
    def findPrimePairs(self, n: int) -> list[list[int]]:
        primes = [True] * n
        for i in range(2, n):
            if primes[i]:
                for j in range(i + i, n, i):
                    primes[j] = False
        ans = []
        for x in range(2, n // 2 + 1):
            y = n - x
            if primes[x] and primes[y]:
                ans.append([x, y])
        return ans

    def run(self):
        # Time Complexity: O(n*loglog(n))
        # Space Complexity: O(n)

        assert self.findPrimePairs(10) == [[3, 7], [5, 5]]
        assert self.findPrimePairs(2) == []
