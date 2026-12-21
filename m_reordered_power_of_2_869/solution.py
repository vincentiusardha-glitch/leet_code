# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0800-0899/0869.Reordered%20Power%20of%202


class Solution:
    def reorderedPowerOf2(self, n: int) -> bool:
        def f(x: int) -> list[int]:
            cnt = [0] * 10
            while x:
                x, v = divmod(x, 10)
                cnt[v] += 1
            return cnt

        target = f(n)
        i = 1
        while i <= 10**9:
            if f(i) == target:
                return True
            i <<= 1
        return False

    def run(self):
        # Time Complexity: O(d^2)
        # Space Complexity: O(d)

        assert self.reorderedPowerOf2(1) == True
        assert self.reorderedPowerOf2(10) == False
