# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3100-3199/3185.Count%20Pairs%20That%20Form%20a%20Complete%20Day%20II
from collections import Counter


class Solution:
    def countCompleteDayPairs(self, hours: list[int]) -> int:
        cnt = Counter()
        ans = 0
        for x in hours:
            ans += cnt[(24 - (x % 24)) % 24]
            cnt[x % 24] += 1
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(C)

        assert self.countCompleteDayPairs([12, 12, 30, 24, 24]) == 2
        assert self.countCompleteDayPairs([72, 48, 24, 3]) == 3
