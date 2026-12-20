# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0100-0199/0187.Repeated%20DNA%20Sequences
from collections import Counter


class Solution:
    def findRepeatedDnaSequences(self, s: str) -> list[str]:
        cnt = Counter()
        ans = []
        for i in range(len(s) - 10 + 1):
            t = s[i : i + 10]
            cnt[t] += 1
            if cnt[t] == 2:
                ans.append(t)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert sorted(self.findRepeatedDnaSequences('AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT')) == sorted(['AAAAACCCCC', 'CCCCCAAAAA'])
        assert sorted(self.findRepeatedDnaSequences('AAAAAAAAAAAAA')) == sorted(['AAAAAAAAAA'])
