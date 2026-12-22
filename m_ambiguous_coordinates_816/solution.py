# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0800-0899/0816.Ambiguous%20Coordinates


class Solution:
    def ambiguousCoordinates(self, s: str) -> list[str]:
        def f(i, j):
            res = []
            for k in range(1, j - i + 1):
                l, r = s[i : i + k], s[i + k : j]
                ok = (l == '0' or not l.startswith('0')) and not r.endswith('0')
                if ok:
                    res.append(l + ('.' if k < j - i else '') + r)
            return res

        n = len(s)
        return [
            f'({x}, {y})' for i in range(2, n - 1) for x in f(1, i) for y in f(i, n - 1)
        ]

    def run(self):
        # Time Complexity: O(n^4)
        # Space Complexity: O(n^4)

        assert sorted(self.ambiguousCoordinates('(123)')) == sorted(['(1, 2.3)', '(1, 23)', '(1.2, 3)', '(12, 3)'])
        assert sorted(self.ambiguousCoordinates('(0123)')) == sorted(['(0, 1.23)', '(0, 12.3)', '(0, 123)', '(0.1, 2.3)', '(0.1, 23)', '(0.12, 3)'])
        assert sorted(self.ambiguousCoordinates('(00011)')) == sorted(['(0, 0.011)', '(0.001, 1)'])
