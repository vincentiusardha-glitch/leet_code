# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1500-1599/1552.Magnetic%20Force%20Between%20Two%20Balls
from math import inf
from bisect import bisect_left


class Solution:
    def maxDistance(self, position: list[int], m: int) -> int:
        def check(f: int) -> bool:
            prev = -inf
            cnt = 0
            for curr in position:
                if curr - prev >= f:
                    prev = curr
                    cnt += 1
            return cnt < m

        position.sort()
        l, r = 1, position[-1]
        return bisect_left(range(l, r + 1), True, key=check)

    def run(self):
        # Time Complexity: O(nlog(n)+nlog(M))
        # Space Complexity: O(log(n))

        assert self.maxDistance([1, 2, 3, 4, 7], 3) == 3
        assert self.maxDistance([5, 4, 3, 2, 1, 1000000000], 2) == 999999999
