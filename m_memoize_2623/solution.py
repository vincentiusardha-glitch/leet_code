import subprocess


class Solution:
    script = """
function memoize(fn) {
    const root = new Map(), result = Symbol();
    return function (...args) {
        let node = root;
        for (const arg of args) {
            if (!node.has(arg)) node.set(arg, new Map());
            node = node.get(arg);
        }
        if (!node.has(result)) node.set(result, fn.apply(this, args));
        return node.get(result);
    };
}
"""

    def run(self) -> None:
        # Time Complexity: O(k)
        # Space Complexity: O(n*k)

        tests = """
const assert = require("node:assert/strict");
(async () => {
let calls = 0;
const f = memoize(() => ++calls), a = {};
assert.equal(f(a), f(a));
assert.equal(f({}), 2);
assert.equal(f(), 3);
})().catch(error => { console.error(error); process.exitCode = 1; });
"""
        result = subprocess.run(["node", "-e", self.script + tests], timeout=10)
        assert result.returncode == 0
