# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2064.Minimized%20Maximum%20of%20Products%20Distributed%20to%20Any%20Store
from bisect import bisect_left


class Solution:
    def minimizedMaximum(self, n: int, quantities: list[int]) -> int:
        def check(x):
            return sum((v + x - 1) // x for v in quantities) <= n

        return 1 + bisect_left(range(1, 10**6), True, key=check)

    def run(self):
        # Time Complexity: O(n*log(M))
        # Space Complexity: O(1)

        assert self.minimizedMaximum(6, [11, 6]) == 3
        assert self.minimizedMaximum(7, [15, 10, 10]) == 5
        assert self.minimizedMaximum(1, [100000]) == 100000
