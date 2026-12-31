# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4100-4199/4106.Find%20Mismatched%20Segments%20Between%20Two%20Strings


class Solution:
    def findMismatchedSegments(self, s1: str, s2: str) -> list[list[str]]:
        ans = []
        n = len(s1)
        i = 0
        while i < n:
            if s1[i] == s2[i]:
                i += 1
                continue
            j = i + 1
            while j < n and s1[j] != s2[j]:
                j += 1
            ans.append([s1[i:j], s2[i:j]])
            i = j
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.findMismatchedSegments('earth', 'empty') == [['ar', 'mp'], ['h', 'y']]
        assert self.findMismatchedSegments('action', 'nation') == [['ac', 'na']]
        assert self.findMismatchedSegments('hot', 'hot') == []
