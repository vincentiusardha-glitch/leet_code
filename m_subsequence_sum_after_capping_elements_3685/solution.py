# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3600-3699/3685.Subsequence%20Sum%20After%20Capping%20Elements
from collections import Counter


class Solution:
    def subsequenceSumAfterCapping(self, nums: list[int], k: int) -> list[bool]:
        counts = Counter(nums)
        ans = []
        possible = 1
        mask = (1 << (k + 1)) - 1
        remaining = len(nums)
        for x in range(1, len(nums) + 1):
            ans.append(any(possible >> (k - j * x) & 1 for j in range(min(remaining, k // x) + 1)))
            for _ in range(counts[x]):
                possible |= (possible << x) & mask
            remaining -= counts[x]
        return ans

    def run(self):
        # Time Complexity: O((n+k*log(n))*k)
        # Space Complexity: O(n+k)

        assert self.subsequenceSumAfterCapping([4, 3, 2, 4], 5) == [False, False, True, True]
        assert self.subsequenceSumAfterCapping([1, 2, 3, 4, 5], 3) == [True, True, True, True, True]
