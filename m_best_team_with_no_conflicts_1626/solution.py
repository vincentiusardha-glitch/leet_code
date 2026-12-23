# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1626.Best%20Team%20With%20No%20Conflicts


class Solution:
    def bestTeamScore(self, scores: list[int], ages: list[int]) -> int:
        arr = sorted(zip(scores, ages))
        n = len(arr)
        f = [0] * n
        for i, (score, age) in enumerate(arr):
            for j in range(i):
                if age >= arr[j][1]:
                    f[i] = max(f[i], f[j])
            f[i] += score
        return max(f)

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.bestTeamScore([1, 3, 5, 10, 15], [1, 2, 3, 4, 5]) == 34
        assert self.bestTeamScore([4, 5, 6, 5], [2, 1, 2, 1]) == 16
        assert self.bestTeamScore([1, 2, 3, 5], [8, 9, 10, 1]) == 6
