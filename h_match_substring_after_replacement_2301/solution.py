# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2301.Match%20Substring%20After%20Replacement
from collections import defaultdict


class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        d = defaultdict(set)
        for a, b in mappings:
            d[a].add(b)
        for i in range(len(s) - len(sub) + 1):
            if all(a == b or a in d[b] for a, b in zip(s[i : i + len(sub)], sub)):
                return True
        return False

    def run(self):
        # Time Complexity: O(n*m)
        # Space Complexity: O(n+m)

        assert (
            self.matchReplacement(
                "fool3e7bar", "leet", [["e", "3"], ["t", "7"], ["t", "8"]]
            )
            == True
        )
        assert self.matchReplacement("fooleetbar", "f00l", [["o", "0"]]) == False
        assert (
            self.matchReplacement(
                "Fool33tbaR",
                "leetd",
                [["e", "3"], ["t", "7"], ["t", "8"], ["d", "b"], ["p", "b"]],
            )
            == True
        )
