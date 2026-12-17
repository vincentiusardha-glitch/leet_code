from functools import cache


class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> list[str]:
        words = set(wordDict)

        @cache
        def sentences(start: int) -> list[str]:
            if start == len(s):
                return [""]
            result = []
            for end in range(start + 1, len(s) + 1):
                word = s[start:end]
                if word in words:
                    for tail in sentences(end):
                        result.append(word + " " + tail if tail else word)
            return result

        return sentences(0)

    def run(self):
        # Time Complexity: O(d + n * 2^n) for d dictionary characters
        # Space Complexity: O(d + n * 2^n)

        assert self.wordBreak("catsanddog", ["cat", "cats", "and", "sand", "dog"]) == [
            "cat sand dog",
            "cats and dog",
        ]
        assert self.wordBreak("ab", ["a"]) == []
        assert self.wordBreak("aa", ["a"]) == ["a a"]
