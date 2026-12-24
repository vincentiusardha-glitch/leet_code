# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2572.Count%20the%20Number%20of%20Square-Free%20Subsets
from collections import Counter


class Solution:
    def squareFreeSubsets(self, nums: list[int]) -> int:
        primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
        cnt = Counter(nums)
        mod = 10**9 + 7
        n = len(primes)
        f = [0] * (1 << n)
        f[0] = pow(2, cnt[1], mod)
        for x in range(2, 31):
            if cnt[x] == 0 or x % 4 == 0 or x % 9 == 0 or x % 25 == 0:
                continue
            mask = 0
            for i, p in enumerate(primes):
                if x % p == 0:
                    mask |= 1 << i
            for state in range((1 << n) - 1, 0, -1):
                if state & mask == mask:
                    f[state] = (f[state] + cnt[x] * f[state ^ mask]) % mod
        return (sum(f) - 1) % mod

    def run(self):
        # Time Complexity: O(n+C*M)
        # Space Complexity: O(M)

        assert self.squareFreeSubsets([3, 4, 4, 5]) == 3
        assert self.squareFreeSubsets([1]) == 1

        # Including the empty subset gives exactly 1,000,000,007 choices.
        nums = (
            [2] * 53 + [3] * 59 + [5] * 54 + [7] * 72 + [11] * 70
            + [6] * 113 + [14] * 143 + [22] * 44 + [30] * 14
        )
        assert self.squareFreeSubsets(nums) == 1_000_000_006
