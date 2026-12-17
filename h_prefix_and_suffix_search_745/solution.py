class WordFilter:
    def __init__(self, words: list[str]):
        self.index = {}
        for index, word in enumerate(words):
            for i in range(1, len(word) + 1):
                for j in range(len(word)):
                    self.index[word[:i], word[j:]] = index

    def f(self, pref: str, suff: str) -> int:
        return self.index.get((pref, suff), -1)


class Solution:
    def run(self):
        # Time Complexity: O(n * L^3) build, O(L) query
        # Space Complexity: O(n * L^3)
        w = WordFilter(["apple", "ape"])
        assert w.f("a", "e") == 1
        assert w.f("a", "z") == -1
        assert w.f("app", "ple") == 0
