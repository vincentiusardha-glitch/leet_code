class Solution:
    def palindromePairs(self, words: list[str]) -> list[list[int]]:
        def prefixes(word: str) -> set[int]:
            # KMP borders of word + separator + reverse are palindromic prefixes.
            text = word + "#" + word[::-1]
            border = [0] * len(text)
            for i in range(1, len(text)):
                j = border[i - 1]
                while j and text[i] != text[j]:
                    j = border[j - 1]
                border[i] = j + (text[i] == text[j])
            sizes = {0}
            j = border[-1]
            while j:
                sizes.add(j)
                j = border[j - 1]
            return sizes

        root = {}
        for i, word in enumerate(words):
            node = root
            pal = prefixes(word)
            for j in reversed(range(len(word))):
                if j + 1 in pal:
                    node.setdefault("tails", []).append(i)
                node = node.setdefault(word[j], {})
            node["end"] = i
            node.setdefault("tails", []).append(i)
        result = []
        for i, word in enumerate(words):
            node = root
            pal = prefixes(word[::-1])
            for j, c in enumerate(word):
                if "end" in node and len(word) - j in pal:
                    result.append([i, node["end"]])
                if c not in node:
                    break
                node = node[c]
            else:
                result.extend([i, k] for k in node.get("tails", []) if k != i)
        return result

    def run(self):
        assert self.palindromePairs(["a", "bca"]) == []
        # Time Complexity: O(total characters + pairs) expected
        # Space Complexity: O(total characters + words) excluding output

        assert self.palindromePairs(["bat", "tab", "cat"]) == [[0, 1], [1, 0]]
        assert self.palindromePairs(["a", ""]) == [[0, 1], [1, 0]]
        assert sorted(self.palindromePairs(["abcd", "dcba", "lls", "s", "sssll"])) == [
            [0, 1],
            [1, 0],
            [2, 4],
            [3, 2],
        ]
