# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2365.Task%20Scheduler%20II
from collections import defaultdict


class Solution:
    def taskSchedulerII(self, tasks: list[int], space: int) -> int:
        day = defaultdict(int)
        ans = 0
        for task in tasks:
            ans += 1
            ans = max(ans, day[task])
            day[task] = ans + space + 1
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.taskSchedulerII([1, 2, 1, 2, 3, 1], 3) == 9
        assert self.taskSchedulerII([5, 8, 8, 5], 2) == 6
