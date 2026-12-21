# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1100-1199/1170.Compare%20Strings%20by%20Frequency%20of%20the%20Smallest%20Character
from string import ascii_lowercase
from collections import Counter
from bisect import bisect_right


class Solution:
    def numSmallerByFrequency(self, queries: list[str], words: list[str]) -> list[int]:
        def f(s: str) -> int:
            cnt = Counter(s)
            return next(cnt[c] for c in ascii_lowercase if cnt[c])

        n = len(words)
        nums = sorted(f(w) for w in words)
        return [n - bisect_right(nums, f(q)) for q in queries]

    def run(self):
        # Time Complexity: O(L+(n+m)*log(m+1))
        # Space Complexity: O(m+n)

        assert self.numSmallerByFrequency(['cbd'], ['zaaaz']) == [1]
        assert self.numSmallerByFrequency(['bbb', 'cc'], ['a', 'aa', 'aaa', 'aaaa']) == [1, 2]
