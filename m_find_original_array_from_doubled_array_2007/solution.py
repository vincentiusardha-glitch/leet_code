# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2007.Find%20Original%20Array%20From%20Doubled%20Array
from collections import Counter


class Solution:
    def findOriginalArray(self, changed: list[int]) -> list[int]:
        changed.sort()
        cnt = Counter(changed)
        ans = []
        for x in changed:
            if cnt[x] == 0:
                continue
            cnt[x] -= 1
            if cnt[x << 1] <= 0:
                return []
            cnt[x << 1] -= 1
            ans.append(x)
        return ans

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(n)

        assert self.findOriginalArray([1, 3, 4, 2, 6, 8]) == [1, 3, 4]
        assert self.findOriginalArray([6, 3, 0, 1]) == []
        assert self.findOriginalArray([1]) == []
