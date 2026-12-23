# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1904.The%20Number%20of%20Full%20Rounds%20You%20Have%20Played


class Solution:
    def numberOfRounds(self, loginTime: str, logoutTime: str) -> int:
        def f(s: str) -> int:
            return int(s[:2]) * 60 + int(s[3:])

        a, b = f(loginTime), f(logoutTime)
        if a > b:
            b += 1440
        a, b = (a + 14) // 15, b // 15
        return max(0, b - a)

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert self.numberOfRounds('09:31', '10:14') == 1
        assert self.numberOfRounds('21:30', '03:00') == 22
