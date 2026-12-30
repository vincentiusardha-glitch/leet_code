# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3600-3699/3659.Partition%20Array%20Into%20K-Distinct%20Groups
from collections import Counter


class Solution:
    def partitionArray(self, nums: list[int], k: int) -> bool:
        m, mod = divmod(len(nums), k)
        if mod:
            return False
        return max(Counter(nums).values()) <= m

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(M)

        assert self.partitionArray([1, 2, 3, 4], 2) == True
        assert self.partitionArray([3, 5, 2, 2], 2) == True
        assert self.partitionArray([1, 5, 2, 3], 3) == False
