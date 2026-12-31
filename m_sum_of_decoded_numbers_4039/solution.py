# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4039.Sum%20of%20Decoded%20Numbers


class Solution:
    def sumDecoded(self, nums: list[int]) -> int:
        mod = 10**9 + 7
        ans = 0
        for v in nums:
            d, w = divmod(v, 10)
            s = str(d)
            x = int(s[:w])
            y = int(s[w:])
            ans = (ans + pow(x, y, mod)) % mod
        return ans

    def run(self):
        # Time Complexity: O(n·d)
        # Space Complexity: O(1)

        assert self.sumDecoded([231]) == 8
        assert self.sumDecoded([2522, 2101]) == 1649
        assert self.sumDecoded([2301]) == 73741817
