import subprocess


class Solution:
    script = """
Array.prototype.snail = function (rowsCount, colsCount) {
    if (this.length !== rowsCount * colsCount) return [];
    return Array.from({length: rowsCount}, (_, r) =>
        Array.from({length: colsCount}, (_, c) =>
            this[c * rowsCount + (c % 2 ? rowsCount - 1 - r : r)]));
};
"""

    def run(self) -> None:
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        tests = """
const assert = require("node:assert/strict");
(async () => {
assert.deepEqual([1,2,3,4].snail(2,2), [[1,4],[2,3]]);
assert.deepEqual([1].snail(2,1), []);
})().catch(error => { console.error(error); process.exitCode = 1; });
"""
        result = subprocess.run(["node", "-e", self.script + tests], timeout=10)
        assert result.returncode == 0
