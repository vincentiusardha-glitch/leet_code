# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2575.Find%20the%20Divisibility%20Array%20of%20a%20String


class Solution:
    def divisibilityArray(self, word: str, m: int) -> list[int]:
        ans = []
        x = 0
        for c in word:
            x = (x * 10 + int(c)) % m
            ans.append(1 if x == 0 else 0)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.divisibilityArray('998244353', 3) == [1, 1, 0, 0, 0, 1, 1, 0, 0]
        assert self.divisibilityArray('1010', 10) == [0, 1, 0, 1]
