from collections import Counter, defaultdict, deque


class Solution:
    def crackSafe(self, n: int, k: int) -> str:
        # Traverse each edge of the de Bruijn graph exactly once.
        start = "0" * (n - 1)
        stack = [(start, "")]
        next_digit = defaultdict(int)
        answer = []
        while stack:
            node, label = stack[-1]
            if next_digit[node] < k:
                c = str(next_digit[node])
                next_digit[node] += 1
                stack.append(((node + c)[1:], c))
            else:
                answer.append(label)
                stack.pop()
        return start + "".join(reversed(answer))

    def run(self):
        # Time Complexity: O(k^n * n)
        # Space Complexity: O(k^n * n)
        for n, k in [(2, 2), (1, 1), (3, 3), (4, 8)]:
            result = self.crackSafe(n, k)
            assert len(result) == k**n + n - 1
            assert set(result) <= set("0123456789"[:k])
            assert len({result[i : i + n] for i in range(k**n)}) == k**n
        assert self.crackSafe(1, 1) == "0"
