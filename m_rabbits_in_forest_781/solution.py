# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0700-0799/0781.Rabbits%20in%20Forest
from collections import Counter


class Solution:
    def numRabbits(self, answers: list[int]) -> int:
        cnt = Counter(answers)
        ans = 0
        for x, v in cnt.items():
            group = x + 1
            ans += (v + group - 1) // group * group
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.numRabbits([1, 1, 2]) == 5
        assert self.numRabbits([10, 10, 10]) == 11
