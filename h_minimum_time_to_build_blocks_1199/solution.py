# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1100-1199/1199.Minimum%20Time%20to%20Build%20Blocks
from heapq import heapify, heappop, heappush


class Solution:
    def minBuildTime(self, blocks: list[int], split: int) -> int:
        heapify(blocks)
        while len(blocks) > 1:
            heappop(blocks)
            heappush(blocks, heappop(blocks) + split)
        return blocks[0]

    def run(self):
        # Time Complexity: O(3^n)
        # Space Complexity: O(2^n)

        assert self.minBuildTime([1], 1) == 1
        assert self.minBuildTime([1, 2], 5) == 7
        assert self.minBuildTime([1, 2, 3], 1) == 4
