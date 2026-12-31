# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3998.Transform%20Binary%20String%20Using%20Subsequence%20Sort
from itertools import accumulate


class Solution:
    def transformStr(self, s: str, strs: list[str]) -> list[bool]:
        prefix = list(accumulate(int(x == "0") for x in s))

        def possible(t: str) -> bool:
            remaining = prefix[-1] - t.count("0")
            if remaining < 0 or remaining > t.count("?"):
                return False
            # Move zeros as far left as possible without changing fixed bits.
            zeros = 0
            for c, needed in zip(t, prefix):
                if c == "0":
                    zeros += 1
                elif c == "?" and remaining:
                    zeros += 1
                    remaining -= 1
                if zeros < needed:
                    return False
            return True

        return [possible(t) for t in strs]

    def run(self):
        # Time Complexity: O(m·n)
        # Space Complexity: O(n+m)

        assert self.transformStr('101', ['1?1', '0?1', '0?0']) == [True, True, False]
        assert self.transformStr('1100', ['0011', '11?1', '1?1?']) == [True, False, True]
        assert self.transformStr('1010', ['0011']) == [True]
