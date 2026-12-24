# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2491.Divide%20Players%20Into%20Teams%20of%20Equal%20Skill


class Solution:
    def dividePlayers(self, skill: list[int]) -> int:
        skill.sort()
        t = skill[0] + skill[-1]
        i, j = 0, len(skill) - 1
        ans = 0
        while i < j:
            if skill[i] + skill[j] != t:
                return -1
            ans += skill[i] * skill[j]
            i, j = i + 1, j - 1
        return ans

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        assert self.dividePlayers([3, 2, 5, 1, 3, 4]) == 22
        assert self.dividePlayers([3, 4]) == 12
        assert self.dividePlayers([1, 1, 2, 3]) == -1
