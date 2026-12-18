# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2296.Design%20a%20Text%20Editor


class TextEditor:
    def __init__(self):
        self.left = []
        self.right = []

    def addText(self, text: str) -> None:
        self.left.extend(list(text))

    def deleteText(self, k: int) -> int:
        k = min(k, len(self.left))
        for _ in range(k):
            self.left.pop()
        return k

    def cursorLeft(self, k: int) -> str:
        k = min(k, len(self.left))
        for _ in range(k):
            self.right.append(self.left.pop())
        return "".join(self.left[-10:])

    def cursorRight(self, k: int) -> str:
        k = min(k, len(self.right))
        for _ in range(k):
            self.left.append(self.right.pop())
        return "".join(self.left[-10:])


class Solution:

    def run(self):
        # Time Complexity: O(q+L)
        # Space Complexity: O(L)

        obj = TextEditor()
        obj.addText("leetcode")
        assert obj.deleteText(4) == 4
        obj.addText("practice")
        assert obj.cursorRight(3) == "etpractice"
        assert obj.cursorLeft(8) == "leet"
        assert obj.deleteText(10) == 4
        assert obj.cursorLeft(2) == ""
        assert obj.cursorRight(6) == "practi"

        obj = TextEditor()
        obj.addText("abc")
        assert obj.cursorLeft(1) == "ab"
