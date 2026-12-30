# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3300-3399/3356.Zero%20Array%20Transformation%20II
from bisect import bisect_left


class Solution:
    def minZeroArray(self, nums: list[int], queries: list[list[int]]) -> int:
        def check(k: int) -> bool:
            d = [0] * (len(nums) + 1)
            for l, r, val in queries[:k]:
                d[l] += val
                d[r + 1] -= val
            s = 0
            for x, y in zip(nums, d):
                s += y
                if x > s:
                    return False
            return True

        m = len(queries)
        l = bisect_left(range(m + 1), True, key=check)
        return -1 if l > m else l

    def run(self):
        # Time Complexity: O((n+m)log(m))
        # Space Complexity: O(n)

        assert self.minZeroArray([2, 0, 2], [[0, 2, 1], [0, 2, 1], [1, 1, 3]]) == 2
        assert self.minZeroArray([4, 3, 2, 1], [[1, 3, 2], [0, 2, 1]]) == -1
