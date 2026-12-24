# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2244.Minimum%20Rounds%20to%20Complete%20All%20Tasks
from collections import Counter


class Solution:
    def minimumRounds(self, tasks: list[int]) -> int:
        cnt = Counter(tasks)
        ans = 0
        for v in cnt.values():
            if v == 1:
                return -1
            ans += v // 3 + (v % 3 != 0)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minimumRounds([2, 2, 3, 3, 2, 4, 4, 4, 4, 4]) == 4
        assert self.minimumRounds([2, 3, 3]) == -1
