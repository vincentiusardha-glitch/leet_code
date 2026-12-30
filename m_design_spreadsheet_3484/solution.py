# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3400-3499/3484.Design%20Spreadsheet


class Spreadsheet:
    def __init__(self, rows: int):
        self.d = {}

    def setCell(self, cell: str, value: int) -> None:
        self.d[cell] = value

    def resetCell(self, cell: str) -> None:
        self.d.pop(cell, None)

    def getValue(self, formula: str) -> int:
        ans = 0
        for cell in formula[1:].split("+"):
            ans += int(cell) if cell[0].isdigit() else self.d.get(cell, 0)
        return ans


class Solution:

    def run(self):
        # Time Complexity: O(L)
        # Space Complexity: O(L)

        obj = Spreadsheet(3)
        assert obj.getValue('=5+7') == 12
        obj.setCell('A1', 10)
        assert obj.getValue('=A1+6') == 16
        obj.setCell('B2', 15)
        assert obj.getValue('=A1+B2') == 25
        obj.resetCell('A1')
        assert obj.getValue('=A1+B2') == 15
