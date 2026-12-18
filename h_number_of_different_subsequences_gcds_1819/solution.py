# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1819.Number%20of%20Different%20Subsequences%20GCDs
from math import gcd


class Solution:
    def countDifferentSubsequenceGCDs(self, nums: list[int]) -> int:
        mx = max(nums)
        vis = set(nums)
        ans = 0
        for x in range(1, mx + 1):
            g = 0
            for y in range(x, mx + 1, x):
                if y in vis:
                    g = gcd(g, y)
                    if g == x:
                        ans += 1
                        break
        return ans

    def run(self):
        # Time Complexity: O(V* log V)
        # Space Complexity: O(V)

        assert self.countDifferentSubsequenceGCDs([6, 10, 3]) == 5
        assert self.countDifferentSubsequenceGCDs([5, 15, 40, 5, 6]) == 7
