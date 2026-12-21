# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1200-1299/1291.Sequential%20Digits


class Solution:
    def sequentialDigits(self, low: int, high: int) -> list[int]:
        ans = []
        for i in range(1, 9):
            x = i
            for j in range(i + 1, 10):
                x = x * 10 + j
                if low <= x <= high:
                    ans.append(x)
        return sorted(ans)

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert self.sequentialDigits(100, 300) == [123, 234]
        assert self.sequentialDigits(1000, 13000) == [1234, 2345, 3456, 4567, 5678, 6789, 12345]
