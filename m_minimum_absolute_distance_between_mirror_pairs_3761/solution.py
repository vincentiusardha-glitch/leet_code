# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3761.Minimum%20Absolute%20Distance%20Between%20Mirror%20Pairs
from math import inf


class Solution:
    def minMirrorPairDistance(self, nums: list[int]) -> int:
        def reverse(x: int) -> int:
            y = 0
            while x:
                v = x % 10
                y = y * 10 + v
                x //= 10
            return y

        pos = {}
        ans = inf
        for i, x in enumerate(nums):
            if x in pos:
                ans = min(ans, i - pos[x])
            pos[reverse(x)] = i
        return -1 if ans == inf else ans

    def run(self):
        # Time Complexity: O(nlog(M))
        # Space Complexity: O(n)

        assert self.minMirrorPairDistance([12, 21, 45, 33, 54]) == 1
        assert self.minMirrorPairDistance([120, 21]) == 1
        assert self.minMirrorPairDistance([21, 120]) == -1
