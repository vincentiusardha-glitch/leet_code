# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0100-0199/0165.Compare%20Version%20Numbers


class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        m, n = len(version1), len(version2)
        i = j = 0
        while i < m or j < n:
            a = b = 0
            while i < m and version1[i] != '.':
                a = a * 10 + int(version1[i])
                i += 1
            while j < n and version2[j] != '.':
                b = b * 10 + int(version2[j])
                j += 1
            if a != b:
                return -1 if a < b else 1
            i, j = i + 1, j + 1
        return 0

    def run(self):
        # Time Complexity: O(m+n)
        # Space Complexity: O(m+n)

        assert self.compareVersion('1.2', '1.10') == -1
        assert self.compareVersion('1.01', '1.001') == 0
        assert self.compareVersion('1.0', '1.0.0.0') == 0
