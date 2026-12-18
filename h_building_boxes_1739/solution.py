# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1739.Building%20Boxes


class Solution:
    def minimumBoxes(self, n: int) -> int:
        s, k = 0, 1
        while s + k * (k + 1) // 2 <= n:
            s += k * (k + 1) // 2
            k += 1
        k -= 1
        ans = k * (k + 1) // 2
        k = 1
        while s < n:
            ans += 1
            s += k
            k += 1
        return ans

    def run(self):
        # Time Complexity: O(log n)
        # Space Complexity: O(1)

        assert self.minimumBoxes(3) == 3
        assert self.minimumBoxes(4) == 3
        assert self.minimumBoxes(10) == 6
