# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2251.Number%20of%20Flowers%20in%20Full%20Bloom
from bisect import bisect_left, bisect_right


class Solution:
    def fullBloomFlowers(
        self, flowers: list[list[int]], people: list[int]
    ) -> list[int]:
        start, end = sorted(a for a, _ in flowers), sorted(b for _, b in flowers)
        return [bisect_right(start, p) - bisect_left(end, p) for p in people]

    def run(self):
        # Time Complexity: O((n+q)* log n)
        # Space Complexity: O(n)

        assert self.fullBloomFlowers(
            [[1, 6], [3, 7], [9, 12], [4, 13]], [2, 3, 7, 11]
        ) == [1, 2, 2, 2]
        assert self.fullBloomFlowers([[1, 10], [3, 3]], [3, 3, 2]) == [2, 2, 1]
