from collections import Counter


class Solution:
    def findSubstring(self, s: str, words: list[str]) -> list[int]:
        width = len(words[0])
        need = Counter(words)
        answer = []
        for start in range(width):
            left = start
            seen = Counter()
            for right in range(start, len(s) - width + 1, width):
                word = s[right : right + width]
                seen[word] += 1
                while seen[word] > need[word]:
                    old = s[left : left + width]
                    seen[old] -= 1
                    if not seen[old]:
                        del seen[old]
                    left += width
                if right + width - left == width * len(words):
                    answer.append(left)
        return answer

    def run(self):
        # Time Complexity: O(len(s) * L + len(words) * L)
        # Space Complexity: O(len(words) * L)

        assert self.findSubstring("barfoobar", ["foo", "bar"]) == [0, 3]
        assert self.findSubstring("aaa", ["a", "a"]) == [0, 1]
        assert self.findSubstring("abc", ["d"]) == []
