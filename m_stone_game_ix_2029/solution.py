# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2029.Stone%20Game%20IX


class Solution:
    def stoneGameIX(self, stones: list[int]) -> bool:
        def check(cnt: list[int]) -> bool:
            if cnt[1] == 0:
                return False
            cnt[1] -= 1
            r = 1 + min(cnt[1], cnt[2]) * 2 + cnt[0]
            if cnt[1] > cnt[2]:
                cnt[1] -= 1
                r += 1
            return r % 2 == 1 and cnt[1] != cnt[2]

        c1 = [0] * 3
        for x in stones:
            c1[x % 3] += 1
        c2 = [c1[0], c1[2], c1[1]]
        return check(c1) or check(c2)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.stoneGameIX([2, 1]) == True
        assert self.stoneGameIX([2]) == False
        assert self.stoneGameIX([5, 1, 2, 4, 3]) == False
