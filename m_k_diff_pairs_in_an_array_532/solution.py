# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0500-0599/0532.K-diff%20Pairs%20in%20an%20Array


class Solution:
    def findPairs(self, nums: list[int], k: int) -> int:
        ans = set()
        vis = set()
        for x in nums:
            if x - k in vis:
                ans.add(x - k)
            if x + k in vis:
                ans.add(x)
            vis.add(x)
        return len(ans)

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        assert self.findPairs([3, 1, 4, 1, 5], 2) == 2
        assert self.findPairs([1, 2, 3, 4, 5], 1) == 4
        assert self.findPairs([1, 3, 1, 5, 4], 0) == 1
