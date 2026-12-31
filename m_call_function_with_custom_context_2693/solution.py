import subprocess


class Solution:
    script = """
Function.prototype.callPolyfill = function (obj, ...args) {
    return Reflect.apply(this, obj, args);
};
"""

    def run(self) -> None:
        # Time Complexity: O(k)
        # Space Complexity: O(k)

        tests = """
const assert = require("node:assert/strict");
(async () => {
function plus(x) { return this.base + x; }
assert.equal(plus.callPolyfill({base: 4}, 9), 13);
})().catch(error => { console.error(error); process.exitCode = 1; });
"""
        result = subprocess.run(["node", "-e", self.script + tests], timeout=10)
        assert result.returncode == 0
