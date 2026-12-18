# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2025.Maximum%20Number%20of%20Ways%20to%20Partition%20an%20Array
from collections import defaultdict


class Solution:
    def waysToPartition(self, nums: list[int], k: int) -> int:
        n = len(nums)
        s = [nums[0]] * n
        right = defaultdict(int)
        for i in range(1, n):
            s[i] = s[i - 1] + nums[i]
            right[s[i - 1]] += 1

        ans = 0
        if s[-1] % 2 == 0:
            ans = right[s[-1] // 2]

        left = defaultdict(int)
        for v, x in zip(s, nums):
            d = k - x
            if (s[-1] + d) % 2 == 0:
                t = left[(s[-1] + d) // 2] + right[(s[-1] - d) // 2]
                if ans < t:
                    ans = t
            left[v] += 1
            right[v] -= 1
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.waysToPartition([2, -1, 2], 3) == 1
        assert self.waysToPartition([0, 0, 0], 1) == 2
        assert (
            self.waysToPartition(
                [22, 4, -25, -20, -15, 15, -16, 7, 19, -10, 0, -13, -14], -33
            )
            == 4
        )
