# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1948.Delete%20Duplicate%20Folders%20in%20System
from collections import defaultdict
from typing import Dict


class Trie:
    def __init__(self):
        self.children: Dict[str, "Trie"] = defaultdict(Trie)
        self.deleted: bool = False


class Solution:
    def deleteDuplicateFolder(self, paths: list[list[str]]) -> list[list[str]]:
        root = Trie()
        for path in paths:
            cur = root
            for name in path:
                if cur.children[name] is None:
                    cur.children[name] = Trie()
                cur = cur.children[name]

        g: Dict[str, Trie] = {}

        def dfs(node: Trie) -> str:
            if not node.children:
                return ""
            subs: list[str] = []
            for name, child in node.children.items():
                subs.append(f"{name}({dfs(child)})")
            s = "".join(sorted(subs))
            if s in g:
                node.deleted = g[s].deleted = True
            else:
                g[s] = node
            return s

        def dfs2(node: Trie) -> None:
            if node.deleted:
                return
            if path:
                ans.append(path[:])
            for name, child in node.children.items():
                path.append(name)
                dfs2(child)
                path.pop()

        dfs(root)
        ans: list[list[str]] = []
        path: list[str] = []
        dfs2(root)
        return ans

    def run(self):
        # Time Complexity: O(L^2)
        # Space Complexity: O(L^2)

        assert sorted(
            self.deleteDuplicateFolder(
                [["a"], ["c"], ["d"], ["a", "b"], ["c", "b"], ["d", "a"]]
            )
        ) == sorted([["d"], ["d", "a"]])
        assert sorted(
            self.deleteDuplicateFolder(
                [
                    ["a"],
                    ["c"],
                    ["a", "b"],
                    ["c", "b"],
                    ["a", "b", "x"],
                    ["a", "b", "x", "y"],
                    ["w"],
                    ["w", "y"],
                ]
            )
        ) == sorted([["c"], ["c", "b"], ["a"], ["a", "b"]])
        assert sorted(
            self.deleteDuplicateFolder([["a", "b"], ["c", "d"], ["c"], ["a"]])
        ) == sorted([["c"], ["c", "d"], ["a"], ["a", "b"]])
