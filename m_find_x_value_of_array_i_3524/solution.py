# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3524.Find%20X%20Value%20of%20Array%20I


class Solution:
    def resultArray(self, nums: list[int], k: int) -> list[int]:
        ans = [0] * k
        f = [0] * k
        for x in nums:
            g = [0] * k
            for r, cnt in enumerate(f):
                g[r * x % k] += cnt
            g[x % k] += 1
            for r, cnt in enumerate(g):
                ans[r] += cnt
            f = g
        return ans

    def run(self):
        # Time Complexity: O(nk)
        # Space Complexity: O(k)

        assert self.resultArray([1, 2, 3, 4, 5], 3) == [9, 2, 4]
        assert self.resultArray([1, 2, 4, 8, 16, 32], 4) == [18, 1, 2, 0]
        assert self.resultArray([1, 1, 2, 1, 1], 2) == [9, 6]
