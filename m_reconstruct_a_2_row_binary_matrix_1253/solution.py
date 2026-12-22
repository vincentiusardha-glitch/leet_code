# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1200-1299/1253.Reconstruct%20a%202-Row%20Binary%20Matrix


class Solution:
    def reconstructMatrix(
        self, upper: int, lower: int, colsum: list[int]
    ) -> list[list[int]]:
        n = len(colsum)
        ans = [[0] * n for _ in range(2)]
        for j, v in enumerate(colsum):
            if v == 2:
                ans[0][j] = ans[1][j] = 1
                upper, lower = upper - 1, lower - 1
            if v == 1:
                if upper > lower:
                    upper -= 1
                    ans[0][j] = 1
                else:
                    lower -= 1
                    ans[1][j] = 1
            if upper < 0 or lower < 0:
                return []
        return ans if lower == upper == 0 else []

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        a,b = self.reconstructMatrix(2,1,[1,1,1])
        assert sum(a) == 2 and sum(b) == 1 and [x+y for x,y in zip(a,b)] == [1,1,1]
