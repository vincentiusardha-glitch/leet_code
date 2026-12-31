# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3200-3299/3265.Count%20Almost%20Equal%20Pairs%20I
from collections import defaultdict


class Solution:
    def countPairs(self, nums: list[int]) -> int:
        nums.sort()
        ans = 0
        cnt = defaultdict(int)
        for x in nums:
            vis = {x}
            s = list(str(x))
            for j in range(len(s)):
                for i in range(j):
                    s[i], s[j] = s[j], s[i]
                    vis.add(int("".join(s)))
                    s[i], s[j] = s[j], s[i]
            ans += sum(cnt[x] for x in vis)
            cnt[x] += 1
        return ans

    def run(self):
        # Time Complexity: O(n(log(n)+log^3M))
        # Space Complexity: O(n+log^2M)

        assert self.countPairs([3, 12, 30, 17, 21]) == 2
        assert self.countPairs([1, 1, 1, 1, 1]) == 10
        assert self.countPairs([123, 231]) == 0
