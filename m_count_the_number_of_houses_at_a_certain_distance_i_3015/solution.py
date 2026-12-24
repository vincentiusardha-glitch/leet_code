# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3000-3099/3015.Count%20the%20Number%20of%20Houses%20at%20a%20Certain%20Distance%20I


class Solution:
    def countOfPairs(self, n: int, x: int, y: int) -> list[int]:
        x, y = x - 1, y - 1
        ans = [0] * n
        for i in range(n):
            for j in range(i + 1, n):
                a = j - i
                b = abs(i - x) + 1 + abs(j - y)
                c = abs(i - y) + 1 + abs(j - x)
                ans[min(a, b, c) - 1] += 2
        return ans

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(1)

        assert self.countOfPairs(3, 1, 3) == [6, 0, 0]
        assert self.countOfPairs(5, 2, 4) == [10, 8, 2, 0, 0]
        assert self.countOfPairs(4, 1, 1) == [6, 4, 2, 0]
