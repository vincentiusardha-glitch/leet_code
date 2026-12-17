from string import ascii_lowercase
from collections import defaultdict


class Solution:
    def findLadders(
        self, beginWord: str, endWord: str, wordList: list[str]
    ) -> list[list[str]]:
        remaining = set(wordList)
        if endWord not in remaining:
            return []
        remaining.discard(beginWord)
        parents = defaultdict(list)
        level = {beginWord}
        while level and endWord not in level:
            following = set()
            for word in level:
                for i in range(len(word)):
                    for c in ascii_lowercase:
                        candidate = word[:i] + c + word[i + 1 :]
                        if candidate in remaining:
                            following.add(candidate)
                            parents[candidate].append(word)
            remaining -= following
            level = following
        answers = []
        path = [endWord]

        def collect(word: str) -> None:
            if word == beginWord:
                answers.append(path[::-1])
                return
            for parent in parents[word]:
                path.append(parent)
                collect(parent)
                path.pop()

        collect(endWord)
        return answers

    def run(self):
        # Time Complexity: O(N * L^2 + P * D) for P shortest paths of length D
        # Space Complexity: O(N * L + E) for E parent links excluding output

        assert sorted(
            self.findLadders("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"])
        ) == [["hit", "hot", "dot", "dog", "cog"], ["hit", "hot", "lot", "log", "cog"]]
        assert self.findLadders("hit", "cog", ["hot"]) == []
        assert self.findLadders("a", "c", ["c"]) == [["a", "c"]]
