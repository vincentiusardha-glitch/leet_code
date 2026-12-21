# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0700-0799/0791.Custom%20Sort%20String


class Solution:
    def customSortString(self, order: str, s: str) -> str:
        d = {c: i for i, c in enumerate(order)}
        return ''.join(sorted(s, key=lambda x: d.get(x, 0)))

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        result = self.customSortString("cba", "abcd")
        assert sorted(result) == list("abcd") and result.replace("d", "") == "cba"
