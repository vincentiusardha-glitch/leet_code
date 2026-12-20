# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0400-0499/0470.Implement%20Rand10%28%29%20Using%20Rand7%28%29


import random


def rand7() -> int:
    return random.randint(1, 7)


# The rand7() API is already defined for you.
# def rand7():
# @return a random integer in the range 1 to 7


class Solution:
    def rand10(self) -> int:
        """
        :rtype: int
        """
        while 1:
            i = rand7() - 1
            j = rand7()
            x = i * 7 + j
            if x <= 40:
                return x % 10 + 1

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert all(1 <= self.rand10() <= 10 for _ in range(100))
