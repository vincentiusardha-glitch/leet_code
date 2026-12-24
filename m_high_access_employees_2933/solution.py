# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2900-2999/2933.High-Access%20Employees
from collections import defaultdict


class Solution:
    def findHighAccessEmployees(self, access_times: list[list[str]]) -> list[str]:
        d = defaultdict(list)
        for name, t in access_times:
            d[name].append(int(t[:2]) * 60 + int(t[2:]))
        ans = []
        for name, ts in d.items():
            ts.sort()
            if any(ts[i] - ts[i - 2] < 60 for i in range(2, len(ts))):
                ans.append(name)
        return ans

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(n)

        assert sorted(self.findHighAccessEmployees([['a', '0549'], ['b', '0457'], ['a', '0532'], ['a', '0621'], ['b', '0540']])) == sorted(['a'])
        assert sorted(self.findHighAccessEmployees([['d', '0002'], ['c', '0808'], ['c', '0829'], ['e', '0215'], ['d', '1508'], ['d', '1444'], ['d', '1410'], ['c', '0809']])) == sorted(['c', 'd'])
        assert sorted(self.findHighAccessEmployees([['cd', '1025'], ['ab', '1025'], ['cd', '1046'], ['cd', '1055'], ['ab', '1124'], ['ab', '1120']])) == sorted(['ab', 'cd'])
