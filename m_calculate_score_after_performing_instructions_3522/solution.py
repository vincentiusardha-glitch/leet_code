# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3522.Calculate%20Score%20After%20Performing%20Instructions


class Solution:
    def calculateScore(self, instructions: list[str], values: list[int]) -> int:
        n = len(values)
        vis = [False] * n
        ans = i = 0
        while 0 <= i < n and not vis[i]:
            vis[i] = True
            if instructions[i][0] == "a":
                ans += values[i]
                i += 1
            else:
                i = i + values[i]
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.calculateScore(['jump', 'add', 'add', 'jump', 'add', 'jump'], [2, 1, 3, 1, -2, -3]) == 1
        assert self.calculateScore(['jump', 'add', 'add'], [3, 1, 1]) == 0
        assert self.calculateScore(['jump'], [0]) == 0
