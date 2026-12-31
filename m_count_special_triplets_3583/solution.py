# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3583.Count%20Special%20Triplets
from collections import Counter


class Solution:
    def specialTriplets(self, nums: list[int]) -> int:
        left = Counter()
        right = Counter(nums)
        ans = 0
        mod = 10**9 + 7
        for x in nums:
            right[x] -= 1
            ans = (ans + left[x * 2] * right[x * 2] % mod) % mod
            left[x] += 1
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.specialTriplets([6, 3, 6]) == 1
        assert self.specialTriplets([0, 1, 0, 0]) == 1
        assert self.specialTriplets([8, 4, 2, 8, 4]) == 2
