# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3811.Number%20of%20Alternating%20XOR%20Partitions
from collections import defaultdict


class Solution:
    def alternatingXOR(self, nums: list[int], target1: int, target2: int) -> int:
        cnt1 = defaultdict(int)
        cnt2 = defaultdict(int)
        cnt2[0] = 1
        ans = pre = 0
        mod = 10**9 + 7
        for x in nums:
            pre ^= x
            a = cnt2[pre ^ target1]
            b = cnt1[pre ^ target2]
            ans = (a + b) % mod
            cnt1[pre] = (cnt1[pre] + a) % mod
            cnt2[pre] = (cnt2[pre] + b) % mod
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.alternatingXOR([2, 3, 1, 4], 1, 5) == 1
        assert self.alternatingXOR([1, 0, 0], 1, 0) == 3
        assert self.alternatingXOR([7], 1, 7) == 0
