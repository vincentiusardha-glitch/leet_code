# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3926.Count%20Valid%20Word%20Occurrences
from collections import defaultdict


class Solution:
    def countWordOccurrences(self, chunks: list[str], queries: list[str]) -> list[int]:
        s = "".join(chunks)
        n = len(s)
        cnt = defaultdict(int)
        i = 0
        while i < n:
            if s[i] in " -":
                i += 1
                continue
            j = i
            while (
                j < n
                and s[j] != " "
                and (s[j] != "-" or (j + 1 < n and s[j + 1] not in " -"))
            ):
                j += 1
            cnt[s[i:j]] += 1
            i = j
        return [cnt[q] for q in queries]

    def run(self):
        # Time Complexity: O(n+M·log(M))
        # Space Complexity: O(M+n)

        assert self.countWordOccurrences(['hello wor', 'ld hello'], ['hello', 'world', 'wor']) == [2, 1, 0]
        assert self.countWordOccurrences(['a-b a--b ', 'a-', 'b'], ['a-b', 'a', 'b']) == [2, 1, 1]
        assert self.countWordOccurrences(['-cat dog- mouse'], ['cat', 'dog', 'mouse', 'cat-dog']) == [1, 1, 1, 0]
