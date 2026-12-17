class Solution:
    def alienOrder(self, words: list[str]) -> str:
        edges = {c: set() for word in words for c in word}
        degree = dict.fromkeys(edges, 0)
        for a, b in zip(words, words[1:]):
            for x, y in zip(a, b):
                if x != y:
                    if y not in edges[x]:
                        edges[x].add(y)
                        degree[y] += 1
                    break
            else:
                if len(a) > len(b):
                    return ""
        ready = [c for c in edges if not degree[c]]
        order = []
        while ready:
            c = ready.pop()
            order.append(c)
            for child in edges[c]:
                degree[child] -= 1
                if not degree[child]:
                    ready.append(child)
        return "".join(order) if len(order) == len(edges) else ""

    def run(self):
        # Time Complexity: O(total letters)
        # Space Complexity: O(V + E) for letters and precedence edges

        assert self.alienOrder(["wrt", "wrf", "er", "ett", "rftt"]) == "wertf"
        assert self.alienOrder(["abc", "ab"]) == ""
        assert self.alienOrder(["z", "x", "z"]) == ""
        assert self.alienOrder(["z", "z"]) == "z"
