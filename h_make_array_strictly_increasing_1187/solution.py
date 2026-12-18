# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1100-1199/1187.Make%20Array%20Strictly%20Increasing
from math import inf
from bisect import bisect_left


class Solution:
    def makeArrayIncreasing(self, arr1: list[int], arr2: list[int]) -> int:
        arr2.sort()
        m = 0
        for x in arr2:
            if m == 0 or x != arr2[m - 1]:
                arr2[m] = x
                m += 1
        arr2 = arr2[:m]
        arr = [-inf] + arr1 + [inf]
        n = len(arr)
        f = [inf] * n
        f[0] = 0
        for i in range(1, n):
            if arr[i - 1] < arr[i]:
                f[i] = f[i - 1]
            j = bisect_left(arr2, arr[i])
            for k in range(1, min(i - 1, j) + 1):
                if arr[i - k - 1] < arr2[j - k]:
                    f[i] = min(f[i], f[i - k - 1] + k)
        return -1 if f[n - 1] >= inf else f[n - 1]

    def run(self):
        # Time Complexity: O(n^2* log m)
        # Space Complexity: O(n^2+m)

        assert self.makeArrayIncreasing([1, 5, 3, 6, 7], [1, 3, 2, 4]) == 1
        assert self.makeArrayIncreasing([1, 5, 3, 6, 7], [4, 3, 1]) == 2
        assert self.makeArrayIncreasing([1, 5, 3, 6, 7], [1, 6, 3, 3]) == -1
