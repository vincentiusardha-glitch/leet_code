# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1898.Maximum%20Number%20of%20Removable%20Characters


class Solution:
    def maximumRemovals(self, s: str, p: str, removable: list[int]) -> int:
        def check(k: int) -> bool:
            rem = [False] * len(s)
            for i in removable[:k]:
                rem[i] = True
            i = j = 0
            while i < len(s) and j < len(p):
                if not rem[i] and p[j] == s[i]:
                    j += 1
                i += 1
            return j == len(p)

        l, r = 0, len(removable)
        while l < r:
            mid = (l + r + 1) >> 1
            if check(mid):
                l = mid
            else:
                r = mid - 1
        return l

    def run(self):
        # Time Complexity: O(n*log(k+2))
        # Space Complexity: O(n)

        assert self.maximumRemovals('abcacb', 'ab', [3, 1, 0]) == 2
        assert self.maximumRemovals('abcbddddd', 'abcd', [3, 2, 1, 4, 5, 6]) == 1
        assert self.maximumRemovals('abcab', 'abc', [0, 1, 2, 3, 4]) == 0
