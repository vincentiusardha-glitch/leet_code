import subprocess


class Solution:
    script = """
function* inorderTraversal(arr) {
    const stack = [arr.values()];
    while (stack.length) {
        const item = stack[stack.length - 1].next();
        if (item.done) stack.pop();
        else if (Array.isArray(item.value)) stack.push(item.value.values());
        else yield item.value;
    }
}
"""

    def run(self) -> None:
        # Time Complexity: O(n)
        # Space Complexity: O(h)

        tests = """
const assert = require("node:assert/strict");
(async () => {
assert.deepEqual([...inorderTraversal([1,[2,[],[3]]])], [1,2,3]);
assert.deepEqual([...inorderTraversal([])], []);
})().catch(error => { console.error(error); process.exitCode = 1; });
"""
        result = subprocess.run(["node", "-e", self.script + tests], timeout=10)
        assert result.returncode == 0
