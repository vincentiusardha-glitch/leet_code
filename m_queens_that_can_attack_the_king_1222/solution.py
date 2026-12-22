# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1200-1299/1222.Queens%20That%20Can%20Attack%20the%20King


class Solution:
    def queensAttacktheKing(
        self, queens: list[list[int]], king: list[int]
    ) -> list[list[int]]:
        n = 8
        s = {(i, j) for i, j in queens}
        ans = []
        for a in range(-1, 2):
            for b in range(-1, 2):
                if a or b:
                    x, y = king
                    while 0 <= x + a < n and 0 <= y + b < n:
                        x, y = x + a, y + b
                        if (x, y) in s:
                            ans.append([x, y])
                            break
        return ans

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert sorted(self.queensAttacktheKing([[0, 1], [1, 0], [4, 0], [0, 4], [3, 3], [2, 4]], [0, 0])) == sorted([[0, 1], [1, 0], [3, 3]])
        assert sorted(self.queensAttacktheKing([[0, 0], [1, 1], [2, 2], [3, 4], [3, 5], [4, 4], [4, 5]], [3, 3])) == sorted([[2, 2], [3, 4], [4, 4]])
