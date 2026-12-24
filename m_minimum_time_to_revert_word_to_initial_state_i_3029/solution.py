# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3000-3099/3029.Minimum%20Time%20to%20Revert%20Word%20to%20Initial%20State%20I


class Solution:
    def minimumTimeToInitialState(self, word: str, k: int) -> int:
        n = len(word)
        for i in range(k, n, k):
            if word[i:] == word[:-i]:
                return i // k
        return (n + k - 1) // k

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.minimumTimeToInitialState('abacaba', 3) == 2
        assert self.minimumTimeToInitialState('abacaba', 4) == 1
        assert self.minimumTimeToInitialState('abcbabcd', 2) == 4
