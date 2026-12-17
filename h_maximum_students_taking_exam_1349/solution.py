# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1349.Maximum%20Students%20Taking%20Exam
from functools import cache


class Solution:
    def maxStudents(self, seats: list[list[str]]) -> int:
        def f(seat: list[str]) -> int:
            mask = 0
            for i, c in enumerate(seat):
                if c == ".":
                    mask |= 1 << i
            return mask

        @cache
        def dfs(seat: int, i: int) -> int:
            ans = 0
            for mask in range(1 << n):
                if (seat | mask) != seat or (mask & (mask << 1)):
                    continue
                cnt = mask.bit_count()
                if i == len(ss) - 1:
                    ans = max(ans, cnt)
                else:
                    nxt = ss[i + 1]
                    nxt &= ~(mask << 1)
                    nxt &= ~(mask >> 1)
                    ans = max(ans, cnt + dfs(nxt, i + 1))
            return ans

        n = len(seats[0])
        ss = [f(s) for s in seats]
        return dfs(ss[0], 0)

    def run(self):
        # Time Complexity: O(m*4^n)
        # Space Complexity: O(m*2^n)

        assert (
            self.maxStudents(
                [
                    ["#", ".", "#", "#", ".", "#"],
                    [".", "#", "#", "#", "#", "."],
                    ["#", ".", "#", "#", ".", "#"],
                ]
            )
            == 4
        )
        assert (
            self.maxStudents(
                [[".", "#"], ["#", "#"], ["#", "."], ["#", "#"], [".", "#"]]
            )
            == 3
        )
        assert (
            self.maxStudents(
                [
                    ["#", ".", ".", ".", "#"],
                    [".", "#", ".", "#", "."],
                    [".", ".", "#", ".", "."],
                    [".", "#", ".", "#", "."],
                    ["#", ".", ".", ".", "#"],
                ]
            )
            == 10
        )
