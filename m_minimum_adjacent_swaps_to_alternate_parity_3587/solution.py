# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3587.Minimum%20Adjacent%20Swaps%20to%20Alternate%20Parity


class Solution:
    def minSwaps(self, nums: list[int]) -> int:
        def calc(k: int) -> int:
            return sum(abs(i - j) for i, j in zip(range(0, len(nums), 2), pos[k]))

        pos = [[], []]
        for i, x in enumerate(nums):
            pos[x & 1].append(i)
        if abs(len(pos[0]) - len(pos[1])) > 1:
            return -1
        if len(pos[0]) > len(pos[1]):
            return calc(0)
        if len(pos[0]) < len(pos[1]):
            return calc(1)
        return min(calc(0), calc(1))

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minSwaps([2, 4, 6, 5, 7]) == 3
        assert self.minSwaps([2, 4, 5, 7]) == 1
        assert self.minSwaps([1, 2, 3]) == 0
        assert self.minSwaps([4, 5, 6, 8]) == -1
