# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2800-2899/2819.Minimum%20Relative%20Loss%20After%20Buying%20Chocolates
from itertools import accumulate
from bisect import bisect_right


class Solution:
    def minimumRelativeLosses(
        self, prices: list[int], queries: list[list[int]]
    ) -> list[int]:
        def f(k: int, m: int) -> int:
            l, r = 0, min(m, bisect_right(prices, k))
            while l < r:
                mid = (l + r) >> 1
                right = m - mid
                if prices[mid] < 2 * k - prices[n - right]:
                    l = mid + 1
                else:
                    r = mid
            return l

        prices.sort()
        s = list(accumulate(prices, initial=0))
        ans = []
        n = len(prices)
        for k, m in queries:
            l = f(k, m)
            r = m - l
            loss = s[l] + 2 * k * r - (s[n] - s[n - r])
            ans.append(loss)
        return ans

    def run(self):
        # Time Complexity: O(n log n+q log n)
        # Space Complexity: O(n)

        assert self.minimumRelativeLosses([1, 9, 22, 10, 19], [[18, 4], [5, 2]]) == [
            34,
            -21,
        ]
        assert self.minimumRelativeLosses(
            [1, 5, 4, 3, 7, 11, 9], [[5, 4], [5, 7], [7, 3], [4, 5]]
        ) == [4, 16, 7, 1]
        assert self.minimumRelativeLosses([5, 6, 7], [[10, 1], [5, 3], [3, 3]]) == [
            5,
            12,
            0,
        ]
