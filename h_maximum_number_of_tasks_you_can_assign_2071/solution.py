# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2071.Maximum%20Number%20of%20Tasks%20You%20Can%20Assign
from collections import deque


class Solution:
    def maxTaskAssign(
        self, tasks: list[int], workers: list[int], pills: int, strength: int
    ) -> int:
        def check(x):
            i = 0
            q = deque()
            p = pills
            for j in range(m - x, m):
                while i < x and tasks[i] <= workers[j] + strength:
                    q.append(tasks[i])
                    i += 1
                if not q:
                    return False
                if q[0] <= workers[j]:
                    q.popleft()
                elif p == 0:
                    return False
                else:
                    p -= 1
                    q.pop()
            return True

        n, m = len(tasks), len(workers)
        tasks.sort()
        workers.sort()
        left, right = 0, min(n, m)
        while left < right:
            mid = (left + right + 1) >> 1
            if check(mid):
                left = mid
            else:
                right = mid - 1
        return left

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.maxTaskAssign([3, 2, 1], [0, 3, 3], 1, 1) == 3
        assert self.maxTaskAssign([5, 4], [0, 0, 0], 1, 5) == 1
        assert self.maxTaskAssign([10, 15, 30], [0, 10, 10, 10, 10], 3, 10) == 2
