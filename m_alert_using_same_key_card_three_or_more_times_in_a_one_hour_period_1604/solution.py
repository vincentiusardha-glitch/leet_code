# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1604.Alert%20Using%20Same%20Key-Card%20Three%20or%20More%20Times%20in%20a%20One%20Hour%20Period
from collections import defaultdict


class Solution:
    def alertNames(self, keyName: list[str], keyTime: list[str]) -> list[str]:
        d = defaultdict(list)
        for name, t in zip(keyName, keyTime):
            t = int(t[:2]) * 60 + int(t[3:])
            d[name].append(t)
        ans = []
        for name, ts in d.items():
            if (n := len(ts)) > 2:
                ts.sort()
                for i in range(n - 2):
                    if ts[i + 2] - ts[i] <= 60:
                        ans.append(name)
                        break
        ans.sort()
        return ans

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(n)

        assert self.alertNames(['daniel', 'daniel', 'daniel', 'luis', 'luis', 'luis', 'luis'], ['10:00', '10:40', '11:00', '09:00', '11:00', '13:00', '15:00']) == ['daniel']
        assert self.alertNames(['alice', 'alice', 'alice', 'bob', 'bob', 'bob', 'bob'], ['12:01', '12:00', '18:00', '21:00', '21:20', '21:30', '23:00']) == ['bob']
