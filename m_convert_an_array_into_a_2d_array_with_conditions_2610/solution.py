# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2600-2699/2610.Convert%20an%20Array%20Into%20a%202D%20Array%20With%20Conditions
from collections import Counter


class Solution:
    def findMatrix(self, nums: list[int]) -> list[list[int]]:
        cnt = Counter(nums)
        ans = []
        for x, v in cnt.items():
            for i in range(v):
                if len(ans) <= i:
                    ans.append([])
                ans[i].append(x)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        for nums in [[1, 3, 4, 1, 2, 3, 1], [1, 2, 3, 4]]:
            rows = self.findMatrix(nums[:])
            assert sorted(x for row in rows for x in row) == sorted(nums)
            assert all(len(row) == len(set(row)) for row in rows)
            assert len(rows) == max(nums.count(x) for x in nums)
