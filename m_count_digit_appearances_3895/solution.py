# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3895.Count%20Digit%20Appearances


class Solution:
    def countDigitOccurrences(self, nums: list[int], digit: int) -> int:
        ans = 0
        for x in nums:
            while x:
                v = x % 10
                if v == digit:
                    ans += 1
                x //= 10
        return ans

    def run(self):
        # Time Complexity: O(n·d)
        # Space Complexity: O(1)

        assert self.countDigitOccurrences([12, 54, 32, 22], 2) == 4
        assert self.countDigitOccurrences([1, 34, 7], 9) == 0
