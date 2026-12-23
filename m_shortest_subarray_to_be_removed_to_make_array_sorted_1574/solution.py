# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1500-1599/1574.Shortest%20Subarray%20to%20be%20Removed%20to%20Make%20Array%20Sorted
from bisect import bisect_left


class Solution:
    def findLengthOfShortestSubarray(self, arr: list[int]) -> int:
        n = len(arr)
        i, j = 0, n - 1
        while i + 1 < n and arr[i] <= arr[i + 1]:
            i += 1
        while j - 1 >= 0 and arr[j - 1] <= arr[j]:
            j -= 1
        if i >= j:
            return 0
        ans = min(n - i - 1, j)
        for l in range(i + 1):
            r = bisect_left(arr, arr[l], lo=j)
            ans = min(ans, r - l - 1)
        return ans

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(1)

        assert self.findLengthOfShortestSubarray([1, 2, 3, 10, 4, 2, 3, 5]) == 3
        assert self.findLengthOfShortestSubarray([5, 4, 3, 2, 1]) == 4
        assert self.findLengthOfShortestSubarray([1, 2, 3]) == 0
