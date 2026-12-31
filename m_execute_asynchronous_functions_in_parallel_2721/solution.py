import subprocess


class Solution:
    script = """
function promiseAll(functions) {
    return new Promise((resolve, reject) => {
        const out = new Array(functions.length);
        let remaining = out.length;
        if (!remaining) resolve(out);
        functions.forEach((fn, i) => {
            fn().then(value => {
                out[i] = value;
                if (--remaining === 0) resolve(out);
            }, reject);
        });
    });
}
"""

    def run(self) -> None:
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        tests = """
const assert = require("node:assert/strict");
(async () => {
assert.deepEqual(await promiseAll([async () => 4, async () => 2]), [4,2]);
await assert.rejects(promiseAll([async () => { throw Error("test"); }]), /test/);
})().catch(error => { console.error(error); process.exitCode = 1; });
"""
        result = subprocess.run(["node", "-e", self.script + tests], timeout=10)
        assert result.returncode == 0
