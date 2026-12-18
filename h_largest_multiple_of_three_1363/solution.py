# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1363.Largest%20Multiple%20of%20Three
from math import inf


class Solution:
    def largestMultipleOfThree(self, digits: list[int]) -> str:
        digits.sort()
        n = len(digits)
        f = [[-inf] * 3 for _ in range(n + 1)]
        f[0][0] = 0
        for i, x in enumerate(digits, 1):
            for j in range(3):
                f[i][j] = max(f[i - 1][j], f[i - 1][(j - x % 3 + 3) % 3] + 1)
        if f[n][0] <= 0:
            return ""
        arr = []
        j = 0
        for i in range(n, 0, -1):
            k = (j - digits[i - 1] % 3 + 3) % 3
            if f[i - 1][k] + 1 == f[i][j]:
                arr.append(digits[i - 1])
                j = k
        i = 0
        while i < len(arr) - 1 and arr[i] == 0:
            i += 1
        return "".join(map(str, arr[i:]))

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.largestMultipleOfThree([8, 1, 9]) == "981"
        assert self.largestMultipleOfThree([8, 6, 7, 1, 0]) == "8760"
        assert self.largestMultipleOfThree([1]) == ""
