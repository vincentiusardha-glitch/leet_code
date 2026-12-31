# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3984.Divisible%20Game


class Solution:
    def divisibleGame(self, nums: list[int]) -> int:
        # A prime divisor scores at least as well as any composite multiple.
        state = {}
        prefix = 0
        best, chosen = -1, 2
        for x in nums:
            value, p = x, 2
            factors = []
            while p * p <= value:
                if value % p == 0:
                    factors.append(p)
                    while value % p == 0:
                        value //= p
                p += 1
            if value > 1:
                factors.append(value)
            for p in factors:
                score = max(0, state.get(p, 0) - prefix) + x
                state[p] = score + prefix + x
                if score > best or (score == best and p < chosen):
                    best, chosen = score, p
            prefix += x
        return best * chosen % 1_000_000_007

    def run(self):
        # Time Complexity: O(n·sqrt(M))
        # Space Complexity: O(n·log(M))

        assert self.divisibleGame([1, 4, 6, 8]) == 36
        assert self.divisibleGame([2, 1, 2]) == 6
        assert self.divisibleGame([1]) == 1000000005
