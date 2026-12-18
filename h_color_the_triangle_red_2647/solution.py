# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2600-2699/2647.Color%20the%20Triangle%20Red


class Solution:
    def colorRed(self, n: int) -> list[list[int]]:
        ans = [[1, 1]]
        k = 0
        for i in range(n, 1, -1):
            if k == 0:
                for j in range(1, i << 1, 2):
                    ans.append([i, j])
            elif k == 1:
                ans.append([i, 2])
            elif k == 2:
                for j in range(3, i << 1, 2):
                    ans.append([i, j])
            else:
                ans.append([i, 1])
            k = (k + 1) % 4
        return ans

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n^2)

        assert sorted(self.colorRed(3)) == [[1, 1], [2, 2], [3, 1], [3, 3], [3, 5]]
        assert sorted(self.colorRed(2)) == [[1, 1], [2, 1], [2, 3]]
