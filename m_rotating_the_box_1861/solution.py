# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1861.Rotating%20the%20Box
from collections import deque


class Solution:
    def rotateTheBox(self, boxGrid: list[list[str]]) -> list[list[str]]:
        m, n = len(boxGrid), len(boxGrid[0])
        ans = [[None] * m for _ in range(n)]
        for i in range(m):
            for j in range(n):
                ans[j][m - i - 1] = boxGrid[i][j]
        for j in range(m):
            q = deque()
            for i in range(n - 1, -1, -1):
                if ans[i][j] == "*":
                    q.clear()
                elif ans[i][j] == ".":
                    q.append(i)
                elif q:
                    ans[q.popleft()][j] = "#"
                    ans[i][j] = "."
                    q.append(i)
        return ans

    def run(self):
        # Time Complexity: O(mn)
        # Space Complexity: O(mn)

        assert list(map(list, self.rotateTheBox([list("#.#")]))) == [["."], ["#"], ["#"]]
        assert list(map(list, self.rotateTheBox([list("#.*.") , list("##*.")]))) == [list("#."), list("##"), list("**"), list("..")]
