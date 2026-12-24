# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2374.Node%20With%20Highest%20Edge%20Score


class Solution:
    def edgeScore(self, edges: list[int]) -> int:
        ans = 0
        cnt = [0] * len(edges)
        for i, j in enumerate(edges):
            cnt[j] += i
            if cnt[ans] < cnt[j] or (cnt[ans] == cnt[j] and j < ans):
                ans = j
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.edgeScore([1, 0, 0, 0, 0, 7, 7, 5]) == 7
        assert self.edgeScore([2, 0, 0, 2]) == 0
