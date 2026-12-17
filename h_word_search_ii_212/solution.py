class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        root = {}
        for word in words:
            node = root
            for c in word:
                node = node.setdefault(c, {})
            node["$"] = word
        found = []

        def visit(i: int, j: int, parent: dict) -> None:
            c = board[i][j]
            if c not in parent:
                return
            node = parent[c]
            if "$" in node:
                found.append(node.pop("$"))
            board[i][j] = "#"
            for x, y in ((i, j + 1), (i + 1, j), (i, j - 1), (i - 1, j)):
                if 0 <= x < len(board) and 0 <= y < len(board[0]):
                    visit(x, y, node)
            board[i][j] = c
            if not node:
                del parent[c]

        for i in range(len(board)):
            for j in range(len(board[0])):
                visit(i, j, root)
        return found

    def run(self):
        # Time Complexity: O(total letters + rows * columns * 3^L)
        # Space Complexity: O(total letters + L)

        assert self.findWords([["a", "b"], ["c", "d"]], ["ab", "ac", "ad"]) == [
            "ab",
            "ac",
        ]
        assert self.findWords([["a"]], ["aa"]) == []
        assert self.findWords([["a", "a"]], ["a", "aa"]) == ["a", "aa"]
