# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0900-0999/0916.Word%20Subsets
from collections import Counter


class Solution:
    def wordSubsets(self, words1: list[str], words2: list[str]) -> list[str]:
        cnt = Counter()
        for b in words2:
            t = Counter(b)
            for c, v in t.items():
                cnt[c] = max(cnt[c], v)
        ans = []
        for a in words1:
            t = Counter(a)
            if all(v <= t[c] for c, v in cnt.items()):
                ans.append(a)
        return ans

    def run(self):
        # Time Complexity: O(L)
        # Space Complexity: O(n)

        assert sorted(self.wordSubsets(['amazon', 'apple', 'facebook', 'google', 'leetcode'], ['e', 'o'])) == sorted(['facebook', 'google', 'leetcode'])
        assert sorted(self.wordSubsets(['amazon', 'apple', 'facebook', 'google', 'leetcode'], ['lc', 'eo'])) == sorted(['leetcode'])
        assert sorted(self.wordSubsets(['acaac', 'cccbb', 'aacbb', 'caacc', 'bcbbb'], ['c', 'cc', 'b'])) == sorted(['cccbb'])
