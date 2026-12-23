# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1985.Find%20the%20Kth%20Largest%20Integer%20in%20the%20Array
from heapq import nlargest


class Solution:
    def kthLargestNumber(self, nums: list[str], k: int) -> str:
        return nlargest(k, nums, key=lambda x: int(x))[k - 1]

    def run(self):
        # Time Complexity: O(n*log(k+1))
        # Space Complexity: O(k)

        assert self.kthLargestNumber(['3', '6', '7', '10'], 4) == '3'
        assert self.kthLargestNumber(['2', '21', '12', '1'], 3) == '2'
        assert self.kthLargestNumber(['0', '0'], 2) == '0'
