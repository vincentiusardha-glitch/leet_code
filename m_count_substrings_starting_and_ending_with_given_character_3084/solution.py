# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3000-3099/3084.Count%20Substrings%20Starting%20and%20Ending%20with%20Given%20Character


class Solution:
    def countSubstrings(self, s: str, c: str) -> int:
        cnt = s.count(c)
        return cnt + cnt * (cnt - 1) // 2

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.countSubstrings('abada', 'a') == 6
        assert self.countSubstrings('zzz', 'z') == 6
