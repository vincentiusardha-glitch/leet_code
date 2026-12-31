import subprocess


class Solution:
    script = """
Array.prototype.groupBy = function (fn) {
    const groups = Object.create(null);
    for (const value of this) {
        const key = fn(value);
        (groups[key] ??= []).push(value);
    }
    return groups;
};
"""

    def run(self) -> None:
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        tests = """
const assert = require("node:assert/strict");
(async () => {
assert.deepEqual([1,2,3].groupBy(x => x % 2)[1], [1,3]);
assert.deepEqual([2].groupBy(() => "__proto__").__proto__, [2]);
})().catch(error => { console.error(error); process.exitCode = 1; });
"""
        result = subprocess.run(["node", "-e", self.script + tests], timeout=10)
        assert result.returncode == 0
