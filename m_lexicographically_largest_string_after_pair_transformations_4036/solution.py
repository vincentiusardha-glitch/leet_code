# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4036.Lexicographically%20Largest%20String%20After%20Pair%20Transformations


class Solution:
    def largestString(self, nums: list[int]) -> list[str]:
        ans = []
        for x in nums:
            s = []
            for j in range(25, -1, -1):
                t = x >> j
                s.append(chr(ord('a') + j) * t)
                x &= (1 << j) - 1
            ans.append(''.join(s))
        return ans

    def run(self):
        # Time Complexity: O(n·B)
        # Space Complexity: O(n·B)

        assert self.largestString([2, 5, 7]) == ['b', 'ca', 'cba']
        assert self.largestString([3, 9, 1]) == ['ba', 'da', 'a']
