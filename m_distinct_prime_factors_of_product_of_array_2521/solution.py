# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2521.Distinct%20Prime%20Factors%20of%20Product%20of%20Array


class Solution:
    def distinctPrimeFactors(self, nums: list[int]) -> int:
        s = set()
        for n in nums:
            i = 2
            while i <= n // i:
                if n % i == 0:
                    s.add(i)
                    while n % i == 0:
                        n //= i
                i += 1
            if n > 1:
                s.add(n)
        return len(s)

    def run(self):
        # Time Complexity: O(n*sqrt(m))
        # Space Complexity: O(m)

        assert self.distinctPrimeFactors([2, 4, 3, 7, 10, 6]) == 4
        assert self.distinctPrimeFactors([2, 4, 8, 16]) == 1
