# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2275.Largest%20Combination%20With%20Bitwise%20AND%20Greater%20Than%20Zero


class Solution:
    def largestCombination(self, candidates: list[int]) -> int:
        ans = 0
        for i in range(max(candidates).bit_length()):
            ans = max(ans, sum(x >> i & 1 for x in candidates))
        return ans

    def run(self):
        # Time Complexity: O(nlog(M))
        # Space Complexity: O(1)

        assert self.largestCombination([16, 17, 71, 62, 12, 24, 14]) == 4
        assert self.largestCombination([8, 8]) == 2
