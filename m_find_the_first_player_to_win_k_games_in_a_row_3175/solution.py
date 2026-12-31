# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3100-3199/3175.Find%20The%20First%20Player%20to%20win%20K%20Games%20in%20a%20Row


class Solution:
    def findWinningPlayer(self, skills: list[int], k: int) -> int:
        n = len(skills)
        k = min(k, n - 1)
        i = cnt = 0
        for j in range(1, n):
            if skills[i] < skills[j]:
                i = j
                cnt = 1
            else:
                cnt += 1
            if cnt == k:
                break
        return i

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.findWinningPlayer([4, 2, 6, 3, 9], 2) == 2
        assert self.findWinningPlayer([2, 5, 4], 3) == 1
