# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3200-3299/3211.Generate%20Binary%20Strings%20Without%20Adjacent%20Zeros


class Solution:
    def validStrings(self, n: int) -> list[str]:
        def dfs(i: int):
            if i >= n:
                ans.append("".join(t))
                return
            for j in range(2):
                if (j == 0 and (i == 0 or t[i - 1] == "1")) or j == 1:
                    t.append(str(j))
                    dfs(i + 1)
                    t.pop()

        ans = []
        t = []
        dfs(0)
        return ans

    def run(self):
        # Time Complexity: O(n2^n)
        # Space Complexity: O(n)

        assert self.validStrings(3) == ['010', '011', '101', '110', '111']
        assert self.validStrings(1) == ['0', '1']
