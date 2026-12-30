# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3600-3699/3654.Minimum%20Sum%20After%20Divisible%20Sum%20Deletions
from math import inf


class Solution:
    def minArraySum(self, nums: list[int], k: int) -> int:
        best = {0: 0}
        quorlathin = nums
        ans = 0
        for x in quorlathin:
            ans += x
            r = ans % k
            ans = best[r] = min(ans, best.get(r, inf))
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(min(n,k))

        assert self.minArraySum([1, 1, 1], 2) == 1
        assert self.minArraySum([3, 1, 4, 1, 5], 3) == 5
