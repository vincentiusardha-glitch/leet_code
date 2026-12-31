# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4100-4199/4104.Count%20Valid%20Substrings%20II


class Solution:
    def countValidSubstrings(self, s: str) -> int:
        a = ab = abc = -1
        total = 0
        for i, c in enumerate(s):
            if c == "a":
                a = i
            elif c == "b":
                ab = a
            else:
                abc = ab
            total += i - abc
        return total

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.countValidSubstrings('abac') == 9
        assert self.countValidSubstrings('abc') == 5
        assert self.countValidSubstrings('ac') == 3
