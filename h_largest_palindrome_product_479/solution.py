class Solution:
    def largestPalindrome(self, n: int) -> int:
        if n == 1:
            return 9
        low = 10 ** (n - 1)
        high = 10**n - 1
        for half in range(high, low - 1, -1):
            value = half * (high + 1) + int(str(half)[::-1])
            # An even-length palindrome has a factor divisible by eleven.
            limit = (value + high - 1) // high
            for factor in range(high - high % 11, limit - 1, -11):
                if value % factor == 0:
                    return value % 1337
        raise ValueError("No product in the supported range")

    def run(self):
        # Time Complexity: O(10^(2n)) worst case
        # Space Complexity: O(n)

        assert self.largestPalindrome(2) == 987
        assert self.largestPalindrome(1) == 9
        assert self.largestPalindrome(3) == 123
        assert self.largestPalindrome(4) == 597
