# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0096.Unique%20Binary%20Search%20Trees


class Solution:
    def numTrees(self, n: int) -> int:
        f = [1] + [0] * n
        for i in range(n + 1):
            for j in range(i):
                f[i] += f[j] * f[i - j - 1]
        return f[n]

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.numTrees(3) == 5
        assert self.numTrees(1) == 1
