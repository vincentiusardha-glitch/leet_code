# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2594.Minimum%20Time%20to%20Repair%20Cars
from math import sqrt
from bisect import bisect_left


class Solution:
    def repairCars(self, ranks: list[int], cars: int) -> int:
        def check(t: int) -> bool:
            return sum(int(sqrt(t // r)) for r in ranks) >= cars

        return bisect_left(range(ranks[0] * cars * cars), True, key=check)

    def run(self):
        # Time Complexity: O(nlog(M))
        # Space Complexity: O(1)

        assert self.repairCars([4, 2, 3, 1], 10) == 16
        assert self.repairCars([5, 1, 8], 6) == 16
