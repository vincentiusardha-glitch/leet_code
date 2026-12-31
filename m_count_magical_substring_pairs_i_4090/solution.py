# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4090.Count%20Magical%20Substring%20Pairs%20I
from collections import defaultdict


class Solution:
    def countMagicalPairs(self, s: str) -> int:
        n = len(s)
        ans = 0
        for j in range(n - 1):
            cnt1 = defaultdict(int)
            cnt = [0] * 27
            for i in range(j, -1, -1):
                cnt1[s[i]] += 1
                cnt[len(cnt1)] += 1

            cnt2 = defaultdict(int)
            for k in range(j + 1, n):
                cnt2[s[k]] += 1
                ans += cnt[len(cnt2)]

        return ans

    def run(self):
        # Time Complexity: O(n²)
        # Space Complexity: O(1)

        assert self.countMagicalPairs('aba') == 2
        assert self.countMagicalPairs('kkk') == 4
        assert self.countMagicalPairs('abcac') == 7
