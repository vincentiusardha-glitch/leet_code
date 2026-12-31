import subprocess


class Solution:
    script = """
function debounce(fn, t) {
    let timer;
    return function (...args) {
        clearTimeout(timer);
        timer = setTimeout(() => fn.apply(this, args), t);
    };
}
"""

    def run(self) -> None:
        # Time Complexity: O(k)
        # Space Complexity: O(k)

        tests = """
const assert = require("node:assert/strict");
(async () => {
const seen = [], f = debounce(x => seen.push(x), 5);
f(1); f(2);
await new Promise(resolve => setTimeout(resolve, 20));
assert.deepEqual(seen, [2]);
})().catch(error => { console.error(error); process.exitCode = 1; });
"""
        result = subprocess.run(["node", "-e", self.script + tests], timeout=10)
        assert result.returncode == 0
