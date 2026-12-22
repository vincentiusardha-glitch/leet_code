# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1043.Partition%20Array%20for%20Maximum%20Sum


class Solution:
    def maxSumAfterPartitioning(self, arr: list[int], k: int) -> int:
        n = len(arr)
        f = [0] * (n + 1)
        for i in range(1, n + 1):
            mx = 0
            for j in range(i, max(0, i - k), -1):
                mx = max(mx, arr[j - 1])
                f[i] = max(f[i], f[j - 1] + mx * (i - j + 1))
        return f[n]

    def run(self):
        # Time Complexity: O(n*k)
        # Space Complexity: O(n)

        assert self.maxSumAfterPartitioning([1, 15, 7, 9, 2, 5, 10], 3) == 84
        assert self.maxSumAfterPartitioning([1, 4, 1, 5, 7, 3, 6, 1, 9, 9, 3], 4) == 83
        assert self.maxSumAfterPartitioning([1], 1) == 1
