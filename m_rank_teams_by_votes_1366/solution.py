# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1366.Rank%20Teams%20by%20Votes
from collections import defaultdict


class Solution:
    def rankTeams(self, votes: list[str]) -> str:
        m = len(votes[0])
        cnt = defaultdict(lambda: [0] * m)
        for vote in votes:
            for i, c in enumerate(vote):
                cnt[c][i] += 1
        return "".join(sorted(cnt, key=lambda c: (cnt[c], -ord(c)), reverse=True))

    def run(self):
        # Time Complexity: O(n*m+m^2*log(m))
        # Space Complexity: O(m^2)

        assert self.rankTeams(['ABC', 'ACB', 'ABC', 'ACB', 'ACB']) == 'ACB'
        assert self.rankTeams(['WXYZ', 'XYZW']) == 'XWYZ'
        assert self.rankTeams(['ZMNAGUEDSJYLBOPHRQICWFXTVK']) == 'ZMNAGUEDSJYLBOPHRQICWFXTVK'
