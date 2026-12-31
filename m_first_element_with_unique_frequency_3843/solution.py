# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3843.First%20Element%20with%20Unique%20Frequency
from collections import Counter


class Solution:
    def firstUniqueFreq(self, nums: list[int]) -> int:
        cnt = Counter(nums)
        freq = Counter(cnt.values())
        for x in nums:
            if freq[cnt[x]] == 1:
                return x
        return -1

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.firstUniqueFreq([20, 10, 30, 30]) == 30
        assert self.firstUniqueFreq([20, 20, 10, 30, 30, 30]) == 20
        assert self.firstUniqueFreq([10, 10, 20, 20]) == -1
