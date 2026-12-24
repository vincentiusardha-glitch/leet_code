# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2217.Find%20Palindrome%20With%20Fixed%20Length


class Solution:
    def kthPalindrome(self, queries: list[int], intLength: int) -> list[int]:
        l = (intLength + 1) >> 1
        start, end = 10 ** (l - 1), 10**l - 1
        ans = []
        for q in queries:
            v = start + q - 1
            if v > end:
                ans.append(-1)
                continue
            s = str(v)
            s += s[::-1][intLength % 2 :]
            ans.append(int(s))
        return ans

    def run(self):
        # Time Complexity: O(q*d)
        # Space Complexity: O(d)

        assert self.kthPalindrome([1, 2, 3, 4, 5, 90], 3) == [101, 111, 121, 131, 141, 999]
        assert self.kthPalindrome([2, 4, 6], 4) == [1111, 1331, 1551]
