# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2306.Naming%20a%20Company


class Solution:
    def distinctNames(self, ideas: list[str]) -> int:
        s = set(ideas)
        f = [[0] * 26 for _ in range(26)]
        for v in ideas:
            i = ord(v[0]) - ord("a")
            t = list(v)
            for j in range(26):
                t[0] = chr(ord("a") + j)
                if "".join(t) not in s:
                    f[i][j] += 1
        ans = 0
        for v in ideas:
            i = ord(v[0]) - ord("a")
            t = list(v)
            for j in range(26):
                t[0] = chr(ord("a") + j)
                if "".join(t) not in s:
                    ans += f[j][i]
        return ans

    def run(self):
        # Time Complexity: O(26*L)
        # Space Complexity: O(L)

        assert self.distinctNames(["coffee", "donuts", "time", "toffee"]) == 6
        assert self.distinctNames(["lack", "back"]) == 0
