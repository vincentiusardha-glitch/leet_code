# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3200-3299/3208.Alternating%20Groups%20II


class Solution:
    def numberOfAlternatingGroups(self, colors: list[int], k: int) -> int:
        n = len(colors)
        ans = cnt = 0
        for i in range(n << 1):
            if i and colors[i % n] == colors[(i - 1) % n]:
                cnt = 1
            else:
                cnt += 1
            ans += i >= n and cnt >= k
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.numberOfAlternatingGroups([0, 1, 0, 1, 0], 3) == 3
        assert self.numberOfAlternatingGroups([0, 1, 0, 0, 1, 0, 1], 6) == 2
        assert self.numberOfAlternatingGroups([1, 1, 0, 1], 4) == 0
