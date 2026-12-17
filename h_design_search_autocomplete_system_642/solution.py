from collections import Counter


class AutocompleteSystem:
    def __init__(self, sentences: list[str], times: list[int]):
        self.frequency = Counter(dict(zip(sentences, times)))
        self.prefix = ""

    def input(self, c: str) -> list[str]:
        if c == "#":
            self.frequency[self.prefix] += 1
            self.prefix = ""
            return []
        self.prefix += c
        matches = [s for s in self.frequency if s.startswith(self.prefix)]
        return sorted(matches, key=lambda s: (-self.frequency[s], s))[:3]


class Solution:
    def run(self):
        # Time Complexity: O(S log(S+1) * L per call for S sentences of length at most L)
        # Space Complexity: O(S * L)
        sys = AutocompleteSystem(["hi", "hello"], [2, 1])
        assert sys.input("h") == ["hi", "hello"]
        assert sys.input("#") == []
        assert sys.input("h") == ["hi", "h", "hello"]
        assert sys.input("i") == ["hi"]
