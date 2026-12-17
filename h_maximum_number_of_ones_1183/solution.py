# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1100-1199/1183.Maximum%20Number%20of%20Ones


class Solution:
    def maximumNumberOfOnes(
        self, width: int, height: int, sideLength: int, maxOnes: int
    ) -> int:
        x = sideLength
        cnt = [0] * (x * x)
        for i in range(width):
            for j in range(height):
                k = (i % x) * x + (j % x)
                cnt[k] += 1
        cnt.sort(reverse=True)
        return sum(cnt[:maxOnes])

    def run(self):
        # Time Complexity: O(n*m)
        # Space Complexity: O(n*m)

        assert self.maximumNumberOfOnes(3, 3, 2, 1) == 4
        assert self.maximumNumberOfOnes(3, 3, 2, 2) == 6
