# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3000-3099/3043.Find%20the%20Length%20of%20the%20Longest%20Common%20Prefix


class Solution:
    def longestCommonPrefix(self, arr1: list[int], arr2: list[int]) -> int:
        s = set()
        for x in arr1:
            while x:
                s.add(x)
                x //= 10
        mx = 0
        for x in arr2:
            while x:
                if x in s:
                    mx = max(mx, x)
                    break
                x //= 10
        return len(str(mx)) if mx else 0

    def run(self):
        # Time Complexity: O(mlog(M)+nlogN)
        # Space Complexity: O(mlog(M))

        assert self.longestCommonPrefix([1, 10, 100], [1000]) == 3
        assert self.longestCommonPrefix([1, 2, 3], [4, 4, 4]) == 0
