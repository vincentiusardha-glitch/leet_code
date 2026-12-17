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
        stack = [(endWord, [endWord])]
        while stack:
            word, path = stack.pop()
            if word == beginWord:
                answers.append(path[::-1])
            for parent in parents[word]:
                stack.append((parent, path + [parent]))
        return answers

    def run(self):
        # Time Complexity: O(N * L^2 + P * D^2) for P shortest paths of length D
        # Space Complexity: O(N * L^2 + N^2) excluding output

        assert sorted(
            self.findLadders("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"])
        ) == [["hit", "hot", "dot", "dog", "cog"], ["hit", "hot", "lot", "log", "cog"]]
        assert self.findLadders("hit", "cog", ["hot"]) == []
        assert self.findLadders("a", "c", ["c"]) == [["a", "c"]]
