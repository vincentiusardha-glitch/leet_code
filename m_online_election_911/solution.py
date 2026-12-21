# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0900-0999/0911.Online%20Election
from collections import Counter
from bisect import bisect_right


class TopVotedCandidate:

    def __init__(self, persons: list[int], times: list[int]):
        cnt = Counter()
        self.times = times
        self.wins = []
        cur = 0
        for p in persons:
            cnt[p] += 1
            if cnt[cur] <= cnt[p]:
                cur = p
            self.wins.append(cur)

    def q(self, t: int) -> int:
        i = bisect_right(self.times, t) - 1
        return self.wins[i]


class Solution:

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        obj = TopVotedCandidate([0, 1, 1, 0, 0, 1, 0], [0, 5, 10, 15, 20, 25, 30])
        assert obj.q(3) == 0
        assert obj.q(12) == 1
        assert obj.q(25) == 1
        assert obj.q(15) == 0
        assert obj.q(24) == 0
        assert obj.q(8) == 1
