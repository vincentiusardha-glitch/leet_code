# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1862.Sum%20of%20Floored%20Pairs
from collections import Counter


class Solution:
    def sumOfFlooredPairs(self, nums: list[int]) -> int:
        mod = 10**9 + 7
        cnt = Counter(nums)
        mx = max(nums)
        s = [0] * (mx + 1)
        for i in range(1, mx + 1):
            s[i] = s[i - 1] + cnt[i]
        ans = 0
        for y in range(1, mx + 1):
            if cnt[y]:
                d = 1
                while d * y <= mx:
                    ans += cnt[y] * d * (s[min(mx, d * y + y - 1)] - s[d * y - 1])
                    ans %= mod
                    d += 1
        return ans

    def run(self):
        # Time Complexity: O(V* log V)
        # Space Complexity: O(V)

        assert self.sumOfFlooredPairs([2, 5, 9]) == 10
        assert self.sumOfFlooredPairs([7, 7, 7, 7, 7, 7, 7]) == 49
