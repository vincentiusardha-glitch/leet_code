from collections import Counter, defaultdict, deque


class Solution:
    def wordsAbbreviation(self, words: list[str]) -> list[str]:
        groups = defaultdict(list)
        for i, w in enumerate(words):
            groups[len(w), w[-1]].append(i)
        lengths = [1] * len(words)
        for group in groups.values():
            group.sort(key=words.__getitem__)
            # The longest common prefix with any competitor occurs with a neighbor.
            for i, j in zip(group, group[1:]):
                k = 0
                while words[i][k] == words[j][k]:
                    k += 1
                lengths[i] = max(lengths[i], k + 1)
                lengths[j] = max(lengths[j], k + 1)
        result = []
        for w, k in zip(words, lengths):
            omitted = len(w) - k - 1
            result.append(w[:k] + str(omitted) + w[-1] if omitted > 1 else w)
        return result

    def run(self):
        # Time Complexity: O(n * L log(n+1)) for maximum length L
        # Space Complexity: O(n) excluding output strings

        assert self.wordsAbbreviation(["internal", "interval", "like"]) == [
            "internal",
            "interval",
            "l2e",
        ]
        assert self.wordsAbbreviation(["dog", "cat"]) == ["dog", "cat"]
        assert self.wordsAbbreviation(["abcdef", "abxdef", "azydef"]) == [
            "abc2f",
            "abx2f",
            "az3f",
        ]
