class Solution:
    def fullJustify(self, words: list[str], maxWidth: int) -> list[str]:
        lines = []
        start = 0
        while start < len(words):
            end = start
            letters = 0
            while (
                end < len(words) and letters + len(words[end]) + end - start <= maxWidth
            ):
                letters += len(words[end])
                end += 1
            gaps = end - start - 1
            if not gaps or end == len(words):
                lines.append(" ".join(words[start:end]).ljust(maxWidth))
            else:
                width, extra = divmod(maxWidth - letters, gaps)
                parts = [
                    words[start + i] + " " * (width + (i < extra)) for i in range(gaps)
                ]
                lines.append("".join(parts) + words[end - 1])
            start = end
        return lines

    def run(self):
        # Time Complexity: O(n * maxWidth)
        # Space Complexity: O(maxWidth) excluding output

        assert self.fullJustify(["a", "b", "c", "dd"], 6) == ["a  b c", "dd    "]
        assert self.fullJustify(["hi"], 4) == ["hi  "]
        assert self.fullJustify(["abc", "x", "y"], 4) == ["abc ", "x y "]
