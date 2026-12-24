# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3000-3099/3020.Find%20the%20Maximum%20Number%20of%20Elements%20in%20Subset
from collections import Counter


class Solution:
    def maximumLength(self, nums: list[int]) -> int:
        cnt = Counter(nums)
        ans = cnt[1] - (cnt[1] % 2 ^ 1)
        del cnt[1]
        for x in cnt:
            t = 0
            while cnt[x] > 1:
                x = x * x
                t += 2
            t += 1 if cnt[x] else -1
            ans = max(ans, t)
        return ans

    def run(self):
        # Time Complexity: O(n*loglog(M))
        # Space Complexity: O(n)

        assert self.maximumLength([5, 4, 1, 2, 2]) == 3
        assert self.maximumLength([1, 3, 2, 4]) == 1
