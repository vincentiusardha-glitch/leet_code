class Solution:
    def getMaxRepetitions(self, s1: str, n1: int, s2: str, n2: int) -> int:
        seen = {}
        blocks = matched = index = 0
        while blocks < n1:
            # The same position in s2 at a block boundary repeats the same cycle.
            if index in seen:
                old, count = seen[index]
                cycles = (n1 - blocks) // (blocks - old)
                if cycles:
                    matched += cycles * (matched - count)
                    blocks += cycles * (blocks - old)
                    continue
            seen[index] = (blocks, matched)
            for c in s1:
                if c == s2[index]:
                    index += 1
                    if index == len(s2):
                        matched += 1
                        index = 0
            blocks += 1
        return matched // n2

    def run(self):
        # Time Complexity: O(len(s1) * len(s2))
        # Space Complexity: O(len(s2))

        assert self.getMaxRepetitions("acb", 4, "ab", 2) == 2
        assert self.getMaxRepetitions("a", 100, "b", 1) == 0
        assert self.getMaxRepetitions("aaa", 1000000, "aa", 3) == 500000
        assert self.getMaxRepetitions("ab", 3, "ba", 1) == 2
