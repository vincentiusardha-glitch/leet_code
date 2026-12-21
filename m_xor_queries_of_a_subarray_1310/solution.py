# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1310.XOR%20Queries%20of%20a%20Subarray
from itertools import accumulate
from operator import xor


class Solution:
    def xorQueries(self, arr: list[int], queries: list[list[int]]) -> list[int]:
        s = list(accumulate(arr, xor, initial=0))
        return [s[r + 1] ^ s[l] for l, r in queries]

    def run(self):
        # Time Complexity: O(n+q)
        # Space Complexity: O(n+q)

        assert self.xorQueries([1, 3, 4, 8], [[0, 1], [1, 2], [0, 3], [3, 3]]) == [2, 7, 14, 8]
        assert self.xorQueries([4, 8, 2, 10], [[2, 3], [1, 3], [0, 0], [0, 3]]) == [8, 0, 4, 4]
