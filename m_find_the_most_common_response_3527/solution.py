# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3527.Find%20the%20Most%20Common%20Response
from collections import Counter


class Solution:
    def findCommonResponse(self, responses: list[list[str]]) -> str:
        cnt = Counter()
        for ws in responses:
            for w in set(ws):
                cnt[w] += 1
        ans = responses[0][0]
        for w, x in cnt.items():
            if cnt[ans] < x or (cnt[ans] == x and w < ans):
                ans = w
        return ans

    def run(self):
        # Time Complexity: O(L)
        # Space Complexity: O(L)

        assert self.findCommonResponse([['good', 'ok', 'good', 'ok'], ['ok', 'bad', 'good', 'ok', 'ok'], ['good'], ['bad']]) == 'good'
        assert self.findCommonResponse([['good', 'ok', 'good'], ['ok', 'bad'], ['bad', 'notsure'], ['great', 'good']]) == 'bad'
