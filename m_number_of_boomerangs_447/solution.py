# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0400-0499/0447.Number%20of%20Boomerangs
from math import dist
from collections import Counter


class Solution:
    def numberOfBoomerangs(self, points: list[list[int]]) -> int:
        ans = 0
        for p1 in points:
            cnt = Counter()
            for p2 in points:
                d = dist(p1, p2)
                ans += cnt[d]
                cnt[d] += 1
        return ans << 1

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.numberOfBoomerangs([[0, 0], [1, 0], [2, 0]]) == 2
        assert self.numberOfBoomerangs([[1, 1], [2, 2], [3, 3]]) == 2
        assert self.numberOfBoomerangs([[1, 1]]) == 0
