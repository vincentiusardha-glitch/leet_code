# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0800-0899/0833.Find%20And%20Replace%20in%20String


class Solution:
    def findReplaceString(
        self, s: str, indices: list[int], sources: list[str], targets: list[str]
    ) -> str:
        n = len(s)
        d = [-1] * n
        for k, (i, src) in enumerate(zip(indices, sources)):
            if s.startswith(src, i):
                d[i] = k
        ans = []
        i = 0
        while i < n:
            if ~d[i]:
                ans.append(targets[d[i]])
                i += len(sources[d[i]])
            else:
                ans.append(s[i])
                i += 1
        return "".join(ans)

    def run(self):
        # Time Complexity: O(n+L)
        # Space Complexity: O(n+L)

        assert self.findReplaceString('abcd', [0, 2], ['a', 'cd'], ['eee', 'ffff']) == 'eeebffff'
        assert self.findReplaceString('abcd', [0, 2], ['ab', 'ec'], ['eee', 'ffff']) == 'eeecd'
