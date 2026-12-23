# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2177.Find%20Three%20Consecutive%20Integers%20That%20Sum%20to%20a%20Given%20Number


class Solution:
    def sumOfThree(self, num: int) -> list[int]:
        x, mod = divmod(num, 3)
        return [] if mod else [x - 1, x, x + 1]

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert self.sumOfThree(33) == [10, 11, 12]
        assert self.sumOfThree(4) == []
