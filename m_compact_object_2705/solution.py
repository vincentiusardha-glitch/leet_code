import subprocess


class Solution:
    script = """
function compactObject(obj) {
    if (!obj || typeof obj !== 'object') return obj;
    if (Array.isArray(obj)) return obj.filter(Boolean).map(compactObject);
    return Object.fromEntries(Object.entries(obj).filter(([,v]) => v)
        .map(([k,v]) => [k, compactObject(v)]));
}
"""

    def run(self) -> None:
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        tests = """
const assert = require("node:assert/strict");
(async () => {
assert.deepEqual(compactObject({a: [0,1,false], b: null, c: {}}), {a:[1], c:{}});
})().catch(error => { console.error(error); process.exitCode = 1; });
"""
        result = subprocess.run(["node", "-e", self.script + tests], timeout=10)
        assert result.returncode == 0
