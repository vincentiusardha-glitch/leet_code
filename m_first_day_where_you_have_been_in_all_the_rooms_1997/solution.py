# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1997.First%20Day%20Where%20You%20Have%20Been%20in%20All%20the%20Rooms


class Solution:
    def firstDayBeenInAllRooms(self, nextVisit: list[int]) -> int:
        n = len(nextVisit)
        f = [0] * n
        mod = 10**9 + 7
        for i in range(1, n):
            f[i] = (f[i - 1] + 1 + f[i - 1] - f[nextVisit[i - 1]] + 1) % mod
        return f[-1]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.firstDayBeenInAllRooms([0, 0]) == 2
        assert self.firstDayBeenInAllRooms([0, 0, 2]) == 6
        assert self.firstDayBeenInAllRooms([0, 1, 2, 0]) == 6
