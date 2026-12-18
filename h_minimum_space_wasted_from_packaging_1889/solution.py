# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1889.Minimum%20Space%20Wasted%20From%20Packaging
from math import inf
from bisect import bisect_right


class Solution:
    def minWastedSpace(self, packages: list[int], boxes: list[list[int]]) -> int:
        mod = 10**9 + 7
        ans = inf
        packages.sort()
        for box in boxes:
            box.sort()
            if packages[-1] > box[-1]:
                continue
            s = i = 0
            for b in box:
                j = bisect_right(packages, b, lo=i)
                s += (j - i) * b
                i = j
            ans = min(ans, s)
        if ans == inf:
            return -1
        return (ans - sum(packages)) % mod

    def run(self):
        # Time Complexity: O(n log n+m* log n)
        # Space Complexity: O(n+m)

        assert self.minWastedSpace([2, 3, 5], [[4, 8], [2, 8]]) == 6
        assert self.minWastedSpace([2, 3, 5], [[1, 4], [2, 3], [3, 4]]) == -1
        assert (
            self.minWastedSpace([3, 5, 8, 10, 11, 12], [[12], [11, 9], [10, 5, 14]])
            == 9
        )
