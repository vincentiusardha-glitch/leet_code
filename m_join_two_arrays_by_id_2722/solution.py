import subprocess


class Solution:
    script = """
function join(arr1, arr2) {
    const byId = new Map();
    for (const row of [...arr1, ...arr2]) {
        byId.set(row.id, {...byId.get(row.id), ...row});
    }
    return [...byId.values()].sort((a,b) => a.id - b.id);
}
"""

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        tests = """
const assert = require("node:assert/strict");
(async () => {
assert.deepEqual(join([{id:2,a:1}], [{id:1},{id:2,a:3}]), [{id:1},{id:2,a:3}]);
})().catch(error => { console.error(error); process.exitCode = 1; });
"""
        result = subprocess.run(["node", "-e", self.script + tests], timeout=10)
        assert result.returncode == 0
