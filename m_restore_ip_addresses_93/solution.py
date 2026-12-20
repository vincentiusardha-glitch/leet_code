# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0093.Restore%20IP%20Addresses


class Solution:
    def restoreIpAddresses(self, s: str) -> list[str]:
        def check(i: int, j: int) -> int:
            if s[i] == "0" and i != j:
                return False
            return 0 <= int(s[i : j + 1]) <= 255

        def dfs(i: int):
            if i >= n and len(t) == 4:
                ans.append(".".join(t))
                return
            if i >= n or len(t) >= 4:
                return
            for j in range(i, min(i + 3, n)):
                if check(i, j):
                    t.append(s[i : j + 1])
                    dfs(j + 1)
                    t.pop()

        n = len(s)
        ans = []
        t = []
        dfs(0)
        return ans

    def run(self):
        # Time Complexity: O(3^4)
        # Space Complexity: O(3^4)

        assert sorted(self.restoreIpAddresses('25525511135')) == sorted(['255.255.11.135', '255.255.111.35'])
        assert sorted(self.restoreIpAddresses('0000')) == sorted(['0.0.0.0'])
        assert sorted(self.restoreIpAddresses('101023')) == sorted(['1.0.10.23', '1.0.102.3', '10.1.0.23', '10.10.2.3', '101.0.2.3'])
