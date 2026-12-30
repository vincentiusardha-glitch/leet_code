# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3600-3699/3690.Split%20and%20Merge%20Array%20Transformation
from itertools import count


class Solution:
    def minSplitMerge(self, nums1: list[int], nums2: list[int]) -> int:
        n = len(nums1)
        target = tuple(nums2)
        start = tuple(nums1)

        q = [start]
        vis = set()
        vis.add(start)

        for ans in count(0):
            t = q
            q = []
            for cur in t:
                if cur == target:
                    return ans
                for l in range(n):
                    for r in range(l, n):
                        remain = list(cur[:l]) + list(cur[r + 1 :])
                        sub = cur[l : r + 1]
                        for i in range(len(remain) + 1):
                            nxt = tuple(remain[:i] + list(sub) + remain[i:])
                            if nxt not in vis:
                                vis.add(nxt)
                                q.append(nxt)

    def run(self):
        # Time Complexity: O(n!n^4)
        # Space Complexity: O(n!n)

        assert self.minSplitMerge([3, 1, 2], [1, 2, 3]) == 1
        assert self.minSplitMerge([1, 1, 2, 3, 4, 5], [5, 4, 3, 2, 1, 1]) == 3
