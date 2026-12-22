# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1387.Sort%20Integers%20by%20The%20Power%20Value
from functools import cache


@cache
def f(x: int) -> int:
    ans = 0
    while x != 1:
        if x % 2 == 0:
            x //= 2
        else:
            x = 3 * x + 1
        ans += 1
    return ans


class Solution:
    def getKth(self, lo: int, hi: int, k: int) -> int:
        return sorted(range(lo, hi + 1), key=f)[k - 1]

    def run(self):
        # Time Complexity: O((hi-lo+1)*(steps+log(hi-lo+2)))
        # Space Complexity: O(hi-lo+1)

        assert self.getKth(12, 15, 2) == 13
        assert self.getKth(7, 11, 4) == 7
