import subprocess


class Solution:
    script = """
class TimeLimitedCache {
    constructor() { this.entries = new Map(); }
    set(key, value, duration) {
        const old = this.entries.get(key);
        if (old) clearTimeout(old.timer);
        const timer = setTimeout(() => this.entries.delete(key), duration);
        this.entries.set(key, {value, timer});
        return !!old;
    }
    get(key) { return this.entries.get(key)?.value ?? -1; }
    count() { return this.entries.size; }
}
"""

    def run(self) -> None:
        # Time Complexity: O(1)
        # Space Complexity: O(n)

        tests = """
const assert = require("node:assert/strict");
(async () => {
const cache = new TimeLimitedCache();
assert.equal(cache.set(1, 3, 100), false);
assert.equal(cache.set(1, 4, 5), true);
assert.equal(cache.get(1), 4);
await new Promise(resolve => setTimeout(resolve, 20));
assert.equal(cache.count(), 0);
})().catch(error => { console.error(error); process.exitCode = 1; });
"""
        result = subprocess.run(["node", "-e", self.script + tests], timeout=10)
        assert result.returncode == 0
