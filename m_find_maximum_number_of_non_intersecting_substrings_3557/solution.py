# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3557.Find%20Maximum%20Number%20of%20Non%20Intersecting%20Substrings


class Solution:
    def maxSubstrings(self, word: str) -> int:
        first = {}
        ans = 0
        for i, c in enumerate(word):
            if i - first.setdefault(c, i) >= 3:
                ans += 1
                first.clear()
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.maxSubstrings('abcdeafdef') == 2
        assert self.maxSubstrings('bcdaaaab') == 1
