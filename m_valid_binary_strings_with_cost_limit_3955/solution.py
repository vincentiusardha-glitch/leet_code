# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3955.Valid%20Binary%20Strings%20With%20Cost%20Limit


class Solution:
    def generateValidStrings(self, n: int, k: int) -> list[str]:
        def dfs(i: int, tot: int):
            if i >= n:
                ans.append("".join(path))
                return
            path.append("0")
            dfs(i + 1, tot)
            path.pop()
            if (not path or path[-1] == "0") and tot + i <= k:
                path.append("1")
                dfs(i + 1, tot + i)
                path.pop()

        ans = []
        path = []
        dfs(0, 0)
        return ans

    def run(self):
        # Time Complexity: O(n·2^n)
        # Space Complexity: O(n·2^n)

        assert self.generateValidStrings(3, 1) == ['000', '010', '100']
        assert self.generateValidStrings(1, 0) == ['0', '1']
