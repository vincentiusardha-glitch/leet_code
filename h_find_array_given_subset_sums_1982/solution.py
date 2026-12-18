# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1982.Find%20Array%20Given%20Subset%20Sums
from sortedcontainers import SortedList


class Solution:
    def recoverArray(self, n: int, sums: list[int]) -> list[int]:
        m = -min(sums)
        sl = SortedList(x + m for x in sums)
        sl.remove(0)
        ans = [sl[0]]
        for i in range(1, n):
            for j in range(1 << i):
                if j >> (i - 1) & 1:
                    s = sum(ans[k] for k in range(i) if j >> k & 1)
                    sl.remove(s)
            ans.append(sl[0])
        for i in range(1 << n):
            s = sum(ans[j] for j in range(n) if i >> j & 1)
            if s == m:
                for j in range(n):
                    if i >> j & 1:
                        ans[j] *= -1
                break
        return ans

    def run(self):
        # Time Complexity: O(n*2^n)
        # Space Complexity: O(2^n)

        for n, sums in [
            (3, [-3, -2, -1, 0, 0, 1, 2, 3]),
            (2, [0, 0, 0, 0]),
            (2, [-1, 0, 0, 1]),
        ]:
            values = self.recoverArray(n, sums.copy())
            assert len(values) == n
            actual = [0]
            for v in values:
                actual += [x + v for x in actual]
            assert sorted(actual) == sorted(sums)
