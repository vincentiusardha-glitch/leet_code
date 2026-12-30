# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3100-3199/3169.Count%20Days%20Without%20Meetings


class Solution:
    def countDays(self, days: int, meetings: list[list[int]]) -> int:
        meetings.sort()
        ans = last = 0
        for st, ed in meetings:
            if last < st:
                ans += st - last - 1
            last = max(last, ed)
        ans += days - last
        return ans

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(log(n))

        assert self.countDays(10, [[5, 7], [1, 3], [9, 10]]) == 2
        assert self.countDays(5, [[2, 4], [1, 3]]) == 1
        assert self.countDays(6, [[1, 6]]) == 0
