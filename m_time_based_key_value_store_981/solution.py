# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0900-0999/0981.Time%20Based%20Key-Value%20Store
from collections import defaultdict
from bisect import bisect_right


class TimeMap:
    def __init__(self):
        self.ktv = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.ktv[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.ktv:
            return ''
        tv = self.ktv[key]
        i = bisect_right(tv, (timestamp, chr(127)))
        return tv[i - 1][1] if i else ''


class Solution:

    def run(self):
        # Time Complexity: O(log(n))
        # Space Complexity: O(n)

        obj = TimeMap()
        obj.set('foo', 'bar', 1)
        assert obj.get('foo', 1) == 'bar'
        assert obj.get('foo', 3) == 'bar'
        obj.set('foo', 'bar2', 4)
        assert obj.get('foo', 4) == 'bar2'
        assert obj.get('foo', 5) == 'bar2'
