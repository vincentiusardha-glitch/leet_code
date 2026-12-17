class Solution:
    def findAllConcatenatedWordsInADict(self, words: list[str]) -> list[str]:
        dictionary = set(words)
        answer = []
        for word in words:
            n = len(word)
            reachable = [True] + [False] * n
            for end in range(1, n + 1):
                reachable[end] = any(
                    reachable[i] and word[i:end] in dictionary
                    for i in range(int(end == n), end)
                )
            if reachable[n]:
                answer.append(word)
        return answer

    def run(self):
        # Time Complexity: O(n * L^3) for n words of maximum length L
        # Space Complexity: O(n + L) excluding input strings

        assert self.findAllConcatenatedWordsInADict(
            ["cat", "cats", "dog", "catsdog", "dogcat"]
        ) == ["catsdog", "dogcat"]
        assert self.findAllConcatenatedWordsInADict(["a"]) == []
        assert self.findAllConcatenatedWordsInADict(["a", "aa", "aaa"]) == ["aa", "aaa"]
