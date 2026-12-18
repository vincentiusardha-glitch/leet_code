from collections import Counter, defaultdict


class Solution:
    def maxGeneticDifference(
        self, parents: list[int], queries: list[list[int]]
    ) -> list[int]:
        children = defaultdict(list)
        for i, p in enumerate(parents):
            children[p].append(i)
        by_node = defaultdict(list)
        for i, (u, x) in enumerate(queries):
            by_node[u].append((i, x))
        answers = [0] * len(queries)
        # Live prefixes represent exactly the nodes on the current root path.
        width = len(parents).bit_length()
        counts = [Counter() for _ in range(width)]
        stack = [(children[-1][0], 1)]
        while stack:
            u, delta = stack.pop()
            for shift, level in enumerate(counts):
                level[u >> shift] += delta
            if delta < 0:
                continue
            for i, x in by_node[u]:
                prefix = 0
                for shift in reversed(range(width)):
                    choice = (prefix << 1) | (((x >> shift) & 1) ^ 1)
                    prefix = choice if counts[shift][choice] else choice ^ 1
                answers[i] = prefix ^ x
            stack.append((u, -1))
            stack.extend((v, 1) for v in children[u])
        return answers

    def run(self):
        # Time Complexity: O((n+q)* log n)
        # Space Complexity: O(n+q)

        assert self.maxGeneticDifference([-1, 0, 1, 1], [[0, 2], [3, 2], [2, 5]]) == [
            2,
            3,
            7,
        ]
        assert self.maxGeneticDifference(
            [3, 7, -1, 2, 0, 7, 0, 2], [[4, 6], [1, 15], [0, 5]]
        ) == [6, 14, 7]
