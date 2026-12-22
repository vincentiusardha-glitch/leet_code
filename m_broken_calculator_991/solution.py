# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0900-0999/0991.Broken%20Calculator


class Solution:
    def brokenCalc(self, startValue: int, target: int) -> int:
        ans = 0
        while startValue < target:
            if target & 1:
                target += 1
            else:
                target >>= 1
            ans += 1
        ans += startValue - target
        return ans

    def run(self):
        # Time Complexity: O(log(target))
        # Space Complexity: O(1)

        assert self.brokenCalc(2, 3) == 2
        assert self.brokenCalc(5, 8) == 2
        assert self.brokenCalc(3, 10) == 3
