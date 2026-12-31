# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4026.Maximum%20Gap%20Between%20Stations


class Solution:
    def maximumGap(self, skill: str, station: str) -> int:
        n, m = len(skill), len(station)
        suf = [0] * n
        j = m - 1
        for i in range(n - 1, 0, -1):
            while station[j] != skill[i]:
                j -= 1
            suf[i] = j
            j -= 1

        ans = pre = 0
        for i in range(n - 1):
            while station[pre] != skill[i]:
                pre += 1
            ans = max(ans, suf[i + 1] - pre)
            pre += 1
        return ans

    def run(self):
        # Time Complexity: O(n+m)
        # Space Complexity: O(n)

        assert self.maximumGap('aa', 'aaaa') == 3
        assert self.maximumGap('xyz', 'xyzz') == 2
        assert self.maximumGap('cbc', 'cbcdbc') == 4
