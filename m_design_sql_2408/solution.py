# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2408.Design%20SQL


class SQL:
    def __init__(self, names: list[str], columns: list[int]):
        self.cols = dict(zip(names, columns))
        self.rows = {name: {} for name in names}
        self.nxt = {name: 1 for name in names}

    def ins(self, name: str, row: list[str]) -> bool:
        if name not in self.cols or len(row) != self.cols[name]:
            return False
        i = self.nxt[name]
        self.rows[name][i] = row
        self.nxt[name] = i + 1
        return True

    def rmv(self, name: str, rowId: int) -> None:
        if name in self.rows:
            self.rows[name].pop(rowId, None)

    def sel(self, name: str, rowId: int, columnId: int) -> str:
        row = self.rows.get(name, {}).get(rowId)
        if row is None or columnId < 1 or columnId > len(row):
            return '<null>'
        return row[columnId - 1]

    def exp(self, name: str) -> list[str]:
        if name not in self.rows:
            return []
        return [
            ','.join([str(i), *self.rows[name][i]]) for i in sorted(self.rows[name])
        ]


class Solution:

    def run(self):
        # Time Complexity: O(r*c)
        # Space Complexity: O(r*c)

        obj = SQL(['one', 'two', 'three'], [2, 3, 1])
        assert obj.ins('two', ['first', 'second', 'third']) == True
        assert obj.sel('two', 1, 3) == 'third'
        assert obj.ins('two', ['fourth', 'fifth', 'sixth']) == True
        assert obj.exp('two') == ['1,first,second,third', '2,fourth,fifth,sixth']
        obj.rmv('two', 1)
        assert obj.sel('two', 2, 2) == 'fifth'
        assert obj.exp('two') == ['2,fourth,fifth,sixth']
