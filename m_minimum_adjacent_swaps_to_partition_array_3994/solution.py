# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3994.Minimum%20Adjacent%20Swaps%20to%20Partition%20Array


class Solution:
    def minAdjacentSwaps(self, nums: list[int], a: int, b: int) -> int:
        high = middle = swaps = 0
        for x in nums:
            if x < a:
                swaps += high + middle
            elif x <= b:
                swaps += high
                middle += 1
            else:
                high += 1
        return swaps % 1_000_000_007

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minAdjacentSwaps([1, 3, 2, 4, 5, 6], 3, 4) == 1
        assert self.minAdjacentSwaps([9, 7, 5, 3], 4, 8) == 5
        assert self.minAdjacentSwaps([3, 7, 5, 9], 4, 8) == 0
