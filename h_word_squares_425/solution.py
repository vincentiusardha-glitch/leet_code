from collections import Counter, defaultdict, deque


class Solution:
    def wordSquares(self, words: list[str]) -> list[list[str]]:
        size = len(words[0])
        prefixes = defaultdict(list)
        for word in words:
            for i in range(size):
                prefixes[word[:i]].append(word)
        square = []
        result = []

        def search() -> None:
            i = len(square)
            if i == size:
                result.append(square.copy())
                return
            prefix = "".join(row[i] for row in square)
            for word in prefixes.get(prefix, []):
                square.append(word)
                search()
                square.pop()

        search()
        return result

    def run(self):
        # Time Complexity: O(L^2 * n^L)
        # Space Complexity: O(n * L^2) excluding output

        assert self.wordSquares(["area", "lead", "wall", "lady", "ball"]) == [
            ["wall", "area", "lead", "lady"],
            ["ball", "area", "lead", "lady"],
        ]
        assert self.wordSquares(["a"]) == [["a"]]
        assert self.wordSquares(["ab"]) == []
