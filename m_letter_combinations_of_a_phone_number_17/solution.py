# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0017.Letter%20Combinations%20of%20a%20Phone%20Number


class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        if not digits:
            return []
        d = ["abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"]
        ans = [""]
        for i in digits:
            s = d[int(i) - 2]
            ans = [a + b for a in ans for b in s]
        return ans

    def run(self):
        # Time Complexity: O(n*4^n)
        # Space Complexity: O(n*4^n)

        assert sorted(self.letterCombinations('23')) == sorted(['ad', 'ae', 'af', 'bd', 'be', 'bf', 'cd', 'ce', 'cf'])
        assert sorted(self.letterCombinations('2')) == sorted(['a', 'b', 'c'])
