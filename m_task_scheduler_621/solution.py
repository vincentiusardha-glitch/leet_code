# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0600-0699/0621.Task%20Scheduler
from collections import Counter


class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        cnt = Counter(tasks)
        x = max(cnt.values())
        s = sum(v == x for v in cnt.values())
        return max(len(tasks), (x - 1) * (n + 1) + s)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.leastInterval(['A', 'A', 'A', 'B', 'B', 'B'], 2) == 8
        assert self.leastInterval(['A', 'C', 'A', 'B', 'D', 'B'], 1) == 6
        assert self.leastInterval(['A', 'A', 'A', 'B', 'B', 'B'], 3) == 10
