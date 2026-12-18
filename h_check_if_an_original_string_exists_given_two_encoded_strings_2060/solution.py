from functools import cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        @cache
        def match(i: int, j: int, gap: int) -> bool:
            # Positive gap counts unmatched wildcard characters from s1.
            if i == len(s1) and j == len(s2):
                return gap == 0
            if gap <= 0:
                for end in range(i, min(i + 3, len(s1))):
                    if not s1[end].isdigit():
                        break
                    if match(end + 1, j, gap + int(s1[i : end + 1])):
                        return True
            if gap >= 0:
                for end in range(j, min(j + 3, len(s2))):
                    if not s2[end].isdigit():
                        break
                    if match(i, end + 1, gap - int(s2[j : end + 1])):
                        return True
            if gap > 0:
                return j < len(s2) and s2[j].isalpha() and match(i, j + 1, gap - 1)
            if gap < 0:
                return i < len(s1) and s1[i].isalpha() and match(i + 1, j, gap + 1)
            return (
                i < len(s1)
                and j < len(s2)
                and s1[i].isalpha()
                and s1[i] == s2[j]
                and match(i + 1, j + 1, 0)
            )

        return match(0, 0, 0)

    def run(self):
        # Time Complexity: O(n*m*1000)
        # Space Complexity: O(n*m*1000)

        assert self.possiblyEquals("internationalization", "i18n") == True
        assert self.possiblyEquals("l123e", "44") == True
        assert self.possiblyEquals("a5b", "c5b") == False
