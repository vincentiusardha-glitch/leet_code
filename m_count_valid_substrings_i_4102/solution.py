# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4100-4199/4102.Count%20Valid%20Substrings%20I


class Solution:
    def countValidSubstrings(self, s: str) -> int:
        start = total = 0
        for i in range(len(s)):
            if i >= 2 and s[i - 2:i + 1] == "abc":
                start = i - 1
            total += i - start + 1
        return total

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.countValidSubstrings('abac') == 10
        assert self.countValidSubstrings('abc') == 5
        assert self.countValidSubstrings('ac') == 3
