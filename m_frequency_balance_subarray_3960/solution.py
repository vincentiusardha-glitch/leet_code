# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3960.Frequency%20Balance%20Subarray
from collections import Counter


class Solution:
    def getLength(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 1
        for l in range(n):
            cnt = Counter()
            freq = Counter()
            for r in range(l, n):
                x = nums[r]
                if freq[cnt[x]]:
                    freq[cnt[x]] -= 1
                    if freq[cnt[x]] == 0:
                        freq.pop(cnt[x])
                cnt[x] += 1
                freq[cnt[x]] += 1
                if (len(cnt) == 1) or (
                    len(freq) == 2
                    and (freq[cnt[x] * 2] or (cnt[x] % 2 == 0 and freq[cnt[x] // 2]))
                ):
                    ans = max(ans, r - l + 1)
        return ans

    def run(self):
        # Time Complexity: O(n²)
        # Space Complexity: O(n)

        assert self.getLength([1, 2, 2, 1, 2, 3, 3, 3]) == 5
        assert self.getLength([5, 5, 5, 5]) == 4
        assert self.getLength([1, 2, 3, 4]) == 1
