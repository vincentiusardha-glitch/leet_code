# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3600-3699/3639.Minimum%20Time%20to%20Activate%20String


class Solution:
    def minTime(self, s: str, order: list[int], k: int) -> int:
        n = len(s)
        total = n * (n + 1) // 2
        if total < k:
            return -1
        size = [0] * (n + 2)
        for t in range(n - 1, -1, -1):
            i = order[t] + 1
            a, b = size[i - 1], size[i + 1]
            total -= (a + 1) * (b + 1)
            if total < k:
                return t
            size[i - a] = size[i + b] = a + b + 1
        return 0

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minTime('abc', [1, 0, 2], 2) == 0
        assert self.minTime('cat', [0, 2, 1], 6) == 2
        assert self.minTime('xy', [0, 1], 4) == -1
