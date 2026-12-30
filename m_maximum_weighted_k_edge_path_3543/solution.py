# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3543.Maximum%20Weighted%20K-Edge%20Path


class Solution:
    def maxWeight(self, n: int, edges: list[list[int]], k: int, t: int) -> int:
        dp = [1] * n
        mask = (1 << t) - 1
        for _ in range(k):
            nxt = [0] * n
            for a, b, w in edges:
                nxt[b] |= (dp[a] << w) & mask
            dp = nxt
        return max(dp).bit_length() - 1

    def run(self):
        # Time Complexity: O(k*(V+E)*t)
        # Space Complexity: O(V*t)

        assert self.maxWeight(3, [[0, 1, 1], [1, 2, 2]], 2, 4) == 3
        assert self.maxWeight(3, [[0, 1, 2], [0, 2, 3]], 1, 3) == 2
        assert self.maxWeight(3, [[0, 1, 6], [1, 2, 8]], 1, 6) == -1
