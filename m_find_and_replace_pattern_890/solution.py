# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0800-0899/0890.Find%20and%20Replace%20Pattern


class Solution:
    def findAndReplacePattern(self, words: list[str], pattern: str) -> list[str]:
        def match(s, t):
            m1, m2 = [0] * 128, [0] * 128
            for i, (a, b) in enumerate(zip(s, t), 1):
                if m1[ord(a)] != m2[ord(b)]:
                    return False
                m1[ord(a)] = m2[ord(b)] = i
            return True

        return [word for word in words if match(word, pattern)]

    def run(self):
        # Time Complexity: O(n*L)
        # Space Complexity: O(n)

        assert sorted(self.findAndReplacePattern(['abc', 'deq', 'mee', 'aqq', 'dkd', 'ccc'], 'abb')) == sorted(['mee', 'aqq'])
        assert sorted(self.findAndReplacePattern(['a', 'b', 'c'], 'a')) == sorted(['a', 'b', 'c'])
