# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3771.Total%20Score%20of%20Dungeon%20Runs
from bisect import bisect_left


class Solution:
    def totalScore(self, hp: int, damage: list[int], requirement: list[int]) -> int:
        prefix = [0]
        ans = 0
        for d, r in zip(damage, requirement):
            total = prefix[-1] + d
            ans += len(prefix) - bisect_left(prefix, total + r - hp)
            prefix.append(total)
        return ans

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        assert self.totalScore(11, [3, 6, 7], [4, 2, 5]) == 3
        assert self.totalScore(2, [10000, 1], [1, 1]) == 1
