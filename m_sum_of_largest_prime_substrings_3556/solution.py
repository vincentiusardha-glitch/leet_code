# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3556.Sum%20of%20Largest%20Prime%20Substrings
from math import sqrt


class Solution:
    def sumOfLargestPrimes(self, s: str) -> int:
        def is_prime(x: int) -> bool:
            if x < 2:
                return False
            return all(x % i for i in range(2, int(sqrt(x)) + 1))

        st = set()
        n = len(s)
        for i in range(n):
            x = 0
            for j in range(i, n):
                x = x * 10 + int(s[j])
                if is_prime(x):
                    st.add(x)
        return sum(sorted(st)[-3:])

    def run(self):
        # Time Complexity: O(n^2sqrt{M})
        # Space Complexity: O(n^2)

        assert self.sumOfLargestPrimes('12234') == 1469
        assert self.sumOfLargestPrimes('111') == 11
