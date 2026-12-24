# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2343.Query%20Kth%20Smallest%20Trimmed%20Number


class Solution:
    def smallestTrimmedNumbers(
        self, nums: list[str], queries: list[list[int]]
    ) -> list[int]:
        ans = []
        for k, trim in queries:
            t = sorted((v[-trim:], i) for i, v in enumerate(nums))
            ans.append(t[k - 1][1])
        return ans

    def run(self):
        # Time Complexity: O(m*log(M)+n*log(n))
        # Space Complexity: O(n)

        assert self.smallestTrimmedNumbers(['102', '473', '251', '814'], [[1, 1], [2, 3], [4, 2], [1, 2]]) == [2, 2, 1, 0]
        assert self.smallestTrimmedNumbers(['24', '37', '96', '04'], [[2, 1], [2, 2]]) == [3, 0]
