# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2900-2999/2902.Count%20of%20Sub-Multisets%20With%20Bounded%20Sum
import collections


class Solution:
    def countSubMultisets(self, nums: list[int], l: int, r: int) -> int:
        kMod = 1_000_000_007
        # dp[i] := # of submultisets of nums with sum i
        dp = [1] + [0] * r
        count = collections.Counter(nums)
        zeros = count.pop(0, 0)

        for num, freq in count.items():
            # stride[i] := dp[i] + dp[i - num] + dp[i - 2 * num] + ...
            stride = dp.copy()
            for i in range(num, r + 1):
                stride[i] += stride[i - num]
            for i in range(r, 0, -1):
                if i >= num * (freq + 1):
                    # dp[i] + dp[i - num] + dp[i - freq * num]
                    dp[i] = stride[i] - stride[i - num * (freq + 1)]
                else:
                    dp[i] = stride[i]

        return (zeros + 1) * sum(dp[l : r + 1]) % kMod

    def run(self):
        # Time Complexity: O(n*r)
        # Space Complexity: O(r)

        assert self.countSubMultisets([1, 2, 2, 3], 6, 6) == 1
        assert self.countSubMultisets([2, 1, 4, 2, 7], 1, 5) == 7
        assert self.countSubMultisets([1, 2, 1, 3, 5, 2], 3, 5) == 9
