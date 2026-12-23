# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2120.Execution%20of%20All%20Suffix%20Instructions%20Staying%20in%20a%20Grid


class Solution:
    def executeInstructions(self, n: int, startPos: list[int], s: str) -> list[int]:
        ans = []
        m = len(s)
        mp = {"L": [0, -1], "R": [0, 1], "U": [-1, 0], "D": [1, 0]}
        for i in range(m):
            x, y = startPos
            t = 0
            for j in range(i, m):
                a, b = mp[s[j]]
                if 0 <= x + a < n and 0 <= y + b < n:
                    x, y, t = x + a, y + b, t + 1
                else:
                    break
            ans.append(t)
        return ans

    def run(self):
        # Time Complexity: O(m^2)
        # Space Complexity: O(m)

        assert self.executeInstructions(3, [0, 1], 'RRDDLU') == [1, 5, 4, 3, 1, 0]
        assert self.executeInstructions(2, [1, 1], 'LURD') == [4, 1, 0, 0]
        assert self.executeInstructions(1, [0, 0], 'LRUD') == [0, 0, 0, 0]
