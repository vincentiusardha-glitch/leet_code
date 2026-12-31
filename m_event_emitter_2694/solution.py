import subprocess


class Solution:
    script = """
class EventEmitter {
    constructor() { this.events = new Map(); }
    subscribe(event, cb) {
        if (!this.events.has(event)) this.events.set(event, new Set());
        const group = this.events.get(event), item = {cb};
        group.add(item);
        return { unsubscribe: () => { group.delete(item); } };
    }
    emit(event, args = []) {
        return Array.from(this.events.get(event) || [], ({cb}) => cb(...args));
    }
}
"""

    def run(self) -> None:
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        tests = """
const assert = require("node:assert/strict");
(async () => {
const e = new EventEmitter(), sub = e.subscribe("x", n => n + 1);
assert.deepEqual(e.emit("x", [5]), [6]);
sub.unsubscribe();
assert.deepEqual(e.emit("x"), []);
})().catch(error => { console.error(error); process.exitCode = 1; });
"""
        result = subprocess.run(["node", "-e", self.script + tests], timeout=10)
        assert result.returncode == 0
