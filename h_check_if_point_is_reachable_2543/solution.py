# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2543.Check%20if%20Point%20Is%20Reachable
from math import gcd


class Solution:
    def isReachable(self, targetX: int, targetY: int) -> bool:
        x = gcd(targetX, targetY)
        return x & (x - 1) == 0

    def run(self):
        # Time Complexity: O(log V)
        # Space Complexity: O(1)

        assert self.isReachable(6, 9) == False
        assert self.isReachable(4, 7) == True
