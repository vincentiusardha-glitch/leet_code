import subprocess


class Solution:
    script = """
function timeLimit(fn, t) {
    return async function (...args) {
        let timer;
        const timeout = new Promise((_, reject) => {
            timer = setTimeout(() => reject("Time Limit Exceeded"), t);
        });
        try {
            return await Promise.race([fn(...args), timeout]);
        } finally {
            clearTimeout(timer);
        }
    };
}
"""

    def run(self) -> None:
        # Time Complexity: O(k)
        # Space Complexity: O(k)

        tests = """
const assert = require("node:assert/strict");
(async () => {
assert.equal(await timeLimit(async x => x, 30)(2), 2);
await assert.rejects(timeLimit(() => new Promise(() => {}), 1)(), e => e === "Time Limit Exceeded");
})().catch(error => { console.error(error); process.exitCode = 1; });
"""
        result = subprocess.run(["node", "-e", self.script + tests], timeout=10)
        assert result.returncode == 0
