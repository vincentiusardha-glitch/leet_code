# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0049.Group%20Anagrams
from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        d = defaultdict(list)
        for s in strs:
            k = ''.join(sorted(s))
            d[k].append(s)
        return list(d.values())

    def run(self):
        # Time Complexity: O(n*k*log(k))
        # Space Complexity: O(n*k)

        assert sorted(map(sorted, self.groupAnagrams(['eat', 'tea', 'tan', 'ate', 'nat', 'bat']))) == sorted(map(sorted, [['bat'], ['nat', 'tan'], ['ate', 'eat', 'tea']]))
        assert sorted(map(sorted, self.groupAnagrams(['']))) == sorted(map(sorted, [['']]))
        assert sorted(map(sorted, self.groupAnagrams(['a']))) == sorted(map(sorted, [['a']]))
