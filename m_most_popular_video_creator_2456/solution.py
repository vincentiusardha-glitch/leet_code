# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2456.Most%20Popular%20Video%20Creator
from collections import defaultdict


class Solution:
    def mostPopularCreator(
        self, creators: list[str], ids: list[str], views: list[int]
    ) -> list[list[str]]:
        cnt = defaultdict(int)
        d = defaultdict(int)
        for k, (c, i, v) in enumerate(zip(creators, ids, views)):
            cnt[c] += v
            if c not in d or views[d[c]] < v or (views[d[c]] == v and ids[d[c]] > i):
                d[c] = k
        mx = max(cnt.values())
        return [[c, ids[d[c]]] for c, x in cnt.items() if x == mx]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.mostPopularCreator(['alice', 'bob', 'alice', 'chris'], ['one', 'two', 'three', 'four'], [5, 10, 5, 4]) == [['alice', 'one'], ['bob', 'two']]
        assert self.mostPopularCreator(['alice', 'alice', 'alice'], ['a', 'b', 'c'], [1, 2, 2]) == [['alice', 'b']]
