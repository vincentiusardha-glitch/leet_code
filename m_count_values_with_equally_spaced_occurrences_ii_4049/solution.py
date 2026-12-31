# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4049.Count%20Values%20With%20Equally%20Spaced%20Occurrences%20II
from collections import defaultdict
from itertools import pairwise


class Solution:
    def countSpecialIntegers(self, nums: list[int]) -> int:
        g = defaultdict(list)
        for i, x in enumerate(nums):
            g[x].append(i)
        ans = 0
        for pos in g.values():
            if len(pos) < 3:
                continue
            d = pos[1] - pos[0]
            if all(j - i == d for i, j in pairwise(pos)):
                ans += 1
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.countSpecialIntegers([1, 8, 1, 5, 1, 5, 8, 5]) == 2
        assert self.countSpecialIntegers([8, 8, 8, 8]) == 1
        assert self.countSpecialIntegers([8, 6, 6, 8, 8]) == 0
