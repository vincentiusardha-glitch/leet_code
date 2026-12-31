# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3400-3499/3428.Maximum%20and%20Minimum%20Sums%20of%20at%20Most%20Size%20K%20Subsequences
from math import comb


class Solution:
    def minMaxSums(self, nums: list[int], k: int) -> int:
        nums.sort()
        mod = 1_000_000_007
        ways, ans = 1, 0
        for i, x in enumerate(nums):
            ans = (ans + ways * (x + nums[-1 - i])) % mod
            ways = (2 * ways - comb(i, k - 1)) % mod
        return ans

    def run(self):
        # Time Complexity: O(n*log(n)+n*k)
        # Space Complexity: O(n)

        assert self.minMaxSums([1, 2, 3], 2) == 24
        assert self.minMaxSums([5, 0, 6], 1) == 22
        assert self.minMaxSums([1, 1, 1], 2) == 12
