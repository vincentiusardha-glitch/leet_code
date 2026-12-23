# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2048.Next%20Greater%20Numerically%20Balanced%20Number
from itertools import count


class Solution:
    def nextBeautifulNumber(self, n: int) -> int:
        for x in count(n + 1):
            y = x
            cnt = [0] * 10
            while y:
                y, v = divmod(y, 10)
                cnt[v] += 1
            if all(v == 0 or i == v for i, v in enumerate(cnt)):
                return x

    def run(self):
        # Time Complexity: O(M-n)
        # Space Complexity: O(1)

        assert self.nextBeautifulNumber(1) == 22
        assert self.nextBeautifulNumber(1000) == 1333
        assert self.nextBeautifulNumber(3000) == 3133
