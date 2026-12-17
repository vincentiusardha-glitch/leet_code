from collections import Counter


class Master:
    """Local judge for the six-letter guessing game."""

    def __init__(self, words: list[str], secret: str):
        self.words = words
        self.secret = secret
        self.calls = 0
        self.found = False

    def guess(self, word: str) -> int:
        self.calls += 1
        assert self.calls <= 10 and word in self.words
        self.found = word == self.secret
        return sum(a == b for a, b in zip(word, self.secret))


class Solution:
    def findSecretWord(self, words: list[str], master: Master) -> None:
        scores = [[sum(a == b for a, b in zip(x, y)) for y in words] for x in words]
        possible = set(range(len(words)))
        unused = possible.copy()
        while possible:

            def rank(i: int) -> tuple[int, bool, int]:
                bins = Counter(scores[i][j] for j in possible)
                return max(bins.values()), i not in possible, i

            guess = min(unused, key=rank)
            unused.remove(guess)
            score = master.guess(words[guess])
            if score == 6:
                return
            possible = {j for j in possible if scores[guess][j] == score}

    def run(self):
        # Time Complexity: O(n^3)
        # Space Complexity: O(n^2)
        for words in [
            ["abcdef", "abcdeg", "abcxyz"],
            ["aaaaaa"],
            ["acckzz", "ccbazz", "eiowzz", "abcczz"],
        ]:
            for secret in words:
                judge = Master(words, secret)
                self.findSecretWord(words, judge)
                assert judge.found
        assert judge.calls <= 10
