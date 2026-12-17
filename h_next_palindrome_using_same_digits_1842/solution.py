# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1842.Next%20Palindrome%20Using%20Same%20Digits


class Solution:
    def nextPalindrome(self, num: str) -> str:
        def next_permutation(nums: list[str]) -> bool:
            n = len(nums) // 2
            i = n - 2
            while i >= 0 and nums[i] >= nums[i + 1]:
                i -= 1
            if i < 0:
                return False
            j = n - 1
            while j >= 0 and nums[j] <= nums[i]:
                j -= 1
            nums[i], nums[j] = nums[j], nums[i]
            nums[i + 1 : n] = nums[i + 1 : n][::-1]
            return True

        nums = list(num)
        if not next_permutation(nums):
            return ""
        n = len(nums)
        for i in range(n // 2):
            nums[n - i - 1] = nums[i]
        return "".join(nums)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.nextPalindrome("1221") == "2112"
        assert self.nextPalindrome("32123") == ""
        assert self.nextPalindrome("45544554") == "54455445"
