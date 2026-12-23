# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1400-1499/1419.Minimum%20Number%20of%20Frogs%20Croaking


class Solution:
    def minNumberOfFrogs(self, croakOfFrogs: str) -> int:
        if len(croakOfFrogs) % 5 != 0:
            return -1
        idx = {c: i for i, c in enumerate('croak')}
        cnt = [0] * 5
        ans = x = 0
        for i in map(idx.get, croakOfFrogs):
            cnt[i] += 1
            if i == 0:
                x += 1
                ans = max(ans, x)
            else:
                if cnt[i - 1] == 0:
                    return -1
                cnt[i - 1] -= 1
                if i == 4:
                    x -= 1
        return -1 if x else ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(C)

        assert self.minNumberOfFrogs('croakcroak') == 1
        assert self.minNumberOfFrogs('crcoakroak') == 2
        assert self.minNumberOfFrogs('croakcrook') == -1
