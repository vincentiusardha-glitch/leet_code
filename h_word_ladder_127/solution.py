from collections import deque
from string import ascii_lowercase


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        remaining = set(wordList)
        remaining.discard(beginWord)
        queue = deque([(beginWord, 1)])
        while queue:
            word, length = queue.popleft()
            if word == endWord:
                return length
            for i in range(len(word)):
                for c in ascii_lowercase:
                    candidate = word[:i] + c + word[i + 1 :]
                    if candidate in remaining:
                        remaining.remove(candidate)
                        queue.append((candidate, length + 1))
        return 0

    def run(self):
        # Time Complexity: O(N * L^2)
        # Space Complexity: O(N * L)

        assert (
            self.ladderLength("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"])
            == 5
        )
        assert self.ladderLength("hit", "cog", ["hot"]) == 0
        assert self.ladderLength("a", "c", ["c"]) == 2
