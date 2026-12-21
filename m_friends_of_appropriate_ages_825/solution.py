# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0800-0899/0825.Friends%20Of%20Appropriate%20Ages


class Solution:
    def numFriendRequests(self, ages: list[int]) -> int:
        cnt = [0] * 121
        for x in ages:
            cnt[x] += 1
        ans = 0
        for ax, x in enumerate(cnt):
            for ay, y in enumerate(cnt):
                if not (ay <= 0.5 * ax + 7 or ay > ax or (ay > 100 and ax < 100)):
                    ans += x * (y - int(ax == ay))
        return ans

    def run(self):
        # Time Complexity: O(n+120^2)
        # Space Complexity: O(120)

        assert self.numFriendRequests([16, 16]) == 2
        assert self.numFriendRequests([16, 17, 18]) == 2
        assert self.numFriendRequests([20, 30, 100, 110, 120]) == 3
