# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2391.Minimum%20Amount%20of%20Time%20to%20Collect%20Garbage


class Solution:
    def garbageCollection(self, garbage: list[str], travel: list[int]) -> int:
        last = {}
        ans = 0
        for i, s in enumerate(garbage):
            ans += len(s)
            for c in s:
                last[c] = i
        ts = 0
        for i, t in enumerate(travel, 1):
            ts += t
            ans += sum(ts for j in last.values() if i == j)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(k)

        assert self.garbageCollection(['G', 'P', 'GP', 'GG'], [2, 4, 3]) == 21
        assert self.garbageCollection(['MMM', 'PGM', 'GP'], [3, 10]) == 37
