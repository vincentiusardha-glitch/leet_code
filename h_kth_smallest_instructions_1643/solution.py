# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1643.Kth%20Smallest%20Instructions
from math import comb


class Solution:
    def kthSmallestPath(self, destination: list[int], k: int) -> str:
        v, h = destination
        ans = []
        for _ in range(h + v):
            if h == 0:
                ans.append("V")
            else:
                x = comb(h + v - 1, h - 1)
                if k > x:
                    ans.append("V")
                    v -= 1
                    k -= x
                else:
                    ans.append("H")
                    h -= 1
        return "".join(ans)

    def run(self):
        # Time Complexity: O((m+n)^2)
        # Space Complexity: O((m+n)^2)

        assert self.kthSmallestPath([2, 3], 1) == "HHHVV"
        assert self.kthSmallestPath([2, 3], 2) == "HHVHV"
        assert self.kthSmallestPath([2, 3], 3) == "HHVVH"
