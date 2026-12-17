# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1788.Maximize%20the%20Beauty%20of%20the%20Garden
from math import inf


class Solution:
    def maximumBeauty(self, flowers: list[int]) -> int:
        s = [0] * (len(flowers) + 1)
        d = {}
        ans = -inf
        for i, v in enumerate(flowers):
            if v in d:
                ans = max(ans, s[i] - s[d[v] + 1] + v * 2)
            else:
                d[v] = i
            s[i + 1] = s[i] + max(v, 0)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.maximumBeauty([1, 2, 3, 1, 2]) == 8
        assert self.maximumBeauty([100, 1, 1, -3, 1]) == 3
        assert self.maximumBeauty([-1, -2, 0, -1]) == -2
