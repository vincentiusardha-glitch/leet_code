# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1200-1299/1255.Maximum%20Score%20Words%20Formed%20by%20Letters
from collections import Counter


class Solution:
    def maxScoreWords(
        self, words: list[str], letters: list[str], score: list[int]
    ) -> int:
        cnt = Counter(letters)
        n = len(words)
        ans = 0
        for i in range(1 << n):
            cur = Counter("".join([words[j] for j in range(n) if i >> j & 1]))
            if all(v <= cnt[c] for c, v in cur.items()):
                t = sum(v * score[ord(c) - ord("a")] for c, v in cur.items())
                ans = max(ans, t)
        return ans

    def run(self):
        # Time Complexity: O(2^n*w)
        # Space Complexity: O(n*w)

        assert (
            self.maxScoreWords(
                ["dog", "cat", "dad", "good"],
                ["a", "a", "c", "d", "d", "d", "g", "o", "o"],
                [
                    1,
                    0,
                    9,
                    5,
                    0,
                    0,
                    3,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    2,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                ],
            )
            == 23
        )
        assert (
            self.maxScoreWords(
                ["xxxz", "ax", "bx", "cx"],
                ["z", "a", "b", "c", "x", "x", "x"],
                [
                    4,
                    4,
                    4,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    5,
                    0,
                    10,
                ],
            )
            == 27
        )
        assert (
            self.maxScoreWords(
                ["leetcode"],
                ["l", "e", "t", "c", "o", "d"],
                [
                    0,
                    0,
                    1,
                    1,
                    1,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    1,
                    0,
                    0,
                    1,
                    0,
                    0,
                    0,
                    0,
                    1,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                ],
            )
            == 0
        )
