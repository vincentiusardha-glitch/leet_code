import subprocess


class Solution:
    script = """
function flat(arr, n) {
    const out = [], stack = [];
    function push(values, depth) {
        for (let i = values.length - 1; i >= 0; --i) stack.push([values[i], depth]);
    }
    push(arr, n);
    while (stack.length) {
        const [value, depth] = stack.pop();
        if (depth && Array.isArray(value)) push(value, depth - 1);
        else out.push(value);
    }
    return out;
}
"""

    def run(self) -> None:
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        tests = """
const assert = require("node:assert/strict");
(async () => {
assert.deepEqual(flat([1,[2,[3]]], 1), [1,2,[3]]);
assert.deepEqual(flat([[1]], 0), [[1]]);
})().catch(error => { console.error(error); process.exitCode = 1; });
"""
        result = subprocess.run(["node", "-e", self.script + tests], timeout=10)
        assert result.returncode == 0
