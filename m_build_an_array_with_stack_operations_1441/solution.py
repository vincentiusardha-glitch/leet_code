# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1400-1499/1441.Build%20an%20Array%20With%20Stack%20Operations


class Solution:
    def buildArray(self, target: list[int], n: int) -> list[str]:
        ans = []
        cur = 1
        for x in target:
            while cur < x:
                ans.extend(["Push", "Pop"])
                cur += 1
            ans.append("Push")
            cur += 1
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.buildArray([1, 3], 3) == ['Push', 'Push', 'Pop', 'Push']
        assert self.buildArray([1, 2, 3], 3) == ['Push', 'Push', 'Push']
        assert self.buildArray([1, 2], 4) == ['Push', 'Push']
