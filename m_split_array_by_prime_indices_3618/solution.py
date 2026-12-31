# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3600-3699/3618.Split%20Array%20by%20Prime%20Indices


m = 10**5 + 10
primes = [True] * m
primes[0] = primes[1] = False
for i in range(2, m):
    if primes[i]:
        for j in range(i + i, m, i):
            primes[j] = False


class Solution:
    def splitArray(self, nums: list[int]) -> int:
        return abs(sum(x if primes[i] else -x for i, x in enumerate(nums)))

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.splitArray([2, 3, 4]) == 1
        assert self.splitArray([-1, 5, 7, 0]) == 3
