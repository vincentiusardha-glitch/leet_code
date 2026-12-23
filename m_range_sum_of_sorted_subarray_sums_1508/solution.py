# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1500-1599/1508.Range%20Sum%20of%20Sorted%20Subarray%20Sums


class Solution:
    def rangeSum(self, nums: list[int], n: int, left: int, right: int) -> int:
        arr = []
        for i in range(n):
            s = 0
            for j in range(i, n):
                s += nums[j]
                arr.append(s)
        arr.sort()
        mod = 10**9 + 7
        return sum(arr[left - 1 : right]) % mod

    def run(self):
        # Time Complexity: O(n^2log(n))
        # Space Complexity: O(n^2)

        assert self.rangeSum([1, 2, 3, 4], 4, 1, 5) == 13
        assert self.rangeSum([1, 2, 3, 4], 4, 3, 4) == 6
        assert self.rangeSum([1, 2, 3, 4], 4, 1, 10) == 50
