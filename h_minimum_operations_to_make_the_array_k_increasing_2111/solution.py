# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2111.Minimum%20Operations%20to%20Make%20the%20Array%20K-Increasing
from bisect import bisect_right


class Solution:
    def kIncreasing(self, arr: list[int], k: int) -> int:
        def lis(arr):
            t = []
            for x in arr:
                idx = bisect_right(t, x)
                if idx == len(t):
                    t.append(x)
                else:
                    t[idx] = x
            return len(arr) - len(t)

        return sum(lis(arr[i::k]) for i in range(k))

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.kIncreasing([5, 4, 3, 2, 1], 1) == 4
        assert self.kIncreasing([4, 1, 5, 2, 6, 2], 2) == 0
        assert self.kIncreasing([4, 1, 5, 2, 6, 2], 3) == 2
