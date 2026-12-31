import subprocess


class Solution:
    script = """
function checkIfInstanceOf(obj, classFunction) {
    if (obj == null || typeof classFunction !== 'function' || !classFunction.prototype) return false;
    return Object.prototype.isPrototypeOf.call(classFunction.prototype, Object(obj));
}
"""

    def run(self) -> None:
        # Time Complexity: O(h)
        # Space Complexity: O(1)

        tests = """
const assert = require("node:assert/strict");
(async () => {
assert(checkIfInstanceOf(1, Number));
assert(checkIfInstanceOf([], Object));
assert(!checkIfInstanceOf(null, Object));
})().catch(error => { console.error(error); process.exitCode = 1; });
"""
        result = subprocess.run(["node", "-e", self.script + tests], timeout=10)
        assert result.returncode == 0
