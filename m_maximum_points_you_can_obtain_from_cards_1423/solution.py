# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1400-1499/1423.Maximum%20Points%20You%20Can%20Obtain%20from%20Cards


class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        ans = s = sum(cardPoints[-k:])
        for i, x in enumerate(cardPoints[:k]):
            s += x - cardPoints[-k + i]
            ans = max(ans, s)
        return ans

    def run(self):
        # Time Complexity: O(k)
        # Space Complexity: O(1)

        assert self.maxScore([1, 2, 3, 4, 5, 6, 1], 3) == 12
        assert self.maxScore([2, 2, 2], 2) == 4
        assert self.maxScore([9, 7, 7, 9, 7, 7, 9], 7) == 55
