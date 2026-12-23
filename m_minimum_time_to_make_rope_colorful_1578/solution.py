# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1500-1599/1578.Minimum%20Time%20to%20Make%20Rope%20Colorful


class Solution:
    def minCost(self, colors: str, neededTime: list[int]) -> int:
        ans = i = 0
        n = len(colors)
        while i < n:
            j = i
            s = mx = 0
            while j < n and colors[j] == colors[i]:
                s += neededTime[j]
                if mx < neededTime[j]:
                    mx = neededTime[j]
                j += 1
            if j - i > 1:
                ans += s - mx
            i = j
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minCost('abaac', [1, 2, 3, 4, 5]) == 3
        assert self.minCost('abc', [1, 2, 3]) == 0
        assert self.minCost('aabaa', [1, 2, 3, 4, 1]) == 2
