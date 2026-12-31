# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4012.Count%20of%20Unfinished%20Tasks%20After%20Each%20Shift
from itertools import accumulate


class Solution:
    def countTasks(self, tasks: list[int], shifts: list[int]) -> list[int]:
        m, n = len(tasks), len(shifts)
        s = list(accumulate(tasks, initial=0))
        ans = [0] * n
        i = cur = 0
        for j in range(n):
            if shifts[j] < tasks[i] - cur:
                cur += shifts[j]
                ans[j] = m - i
            else:
                t = shifts[j] - (tasks[i] - cur)
                if t >= s[-1] - s[i + 1]:
                    i = cur = 0
                else:
                    l, r = i + 1, m
                    while l < r:
                        mid = (l + r) >> 1
                        if t < s[mid + 1] - s[i + 1]:
                            r = mid
                        else:
                            l = mid + 1
                    cur = t - (s[l] - s[i + 1])
                    i = l
                    ans[j] = m - i
        return ans

    def run(self):
        # Time Complexity: O(n·log(n))
        # Space Complexity: O(n)

        assert self.countTasks([1, 4, 4], [9, 1, 4]) == [0, 2, 1]
        assert self.countTasks([2, 3, 4], [20, 4, 5]) == [0, 2, 0]
        assert self.countTasks([4, 2], [3, 6, 1]) == [2, 0, 2]
