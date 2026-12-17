from collections import Counter, defaultdict, deque


class Solution:
    def movesToStamp(self, stamp: str, target: str) -> list[int]:
        # Undo exact matches first. Each erased character frees dependent windows.
        waiting = [[] for _ in target]
        missing = [0] * (len(target) - len(stamp) + 1)
        queue = deque()
        for start in range(len(missing)):
            for j, c in enumerate(stamp):
                if c != target[start + j]:
                    missing[start] += 1
                    waiting[start + j].append(start)
            if not missing[start]:
                queue.append(start)
        erased = set()
        moves = []
        while queue:
            i = queue.popleft()
            if all(p in erased for p in range(i, i + len(stamp))):
                continue
            moves.append(i)
            for p in range(i, i + len(stamp)):
                if p in erased:
                    continue
                erased.add(p)
                for start in waiting[p]:
                    missing[start] -= 1
                    if missing[start] == 0:
                        queue.append(start)
        return moves[::-1] if len(erased) == len(target) else []

    def run(self):
        # Time Complexity: O(mn)
        # Space Complexity: O(mn)

        assert self.movesToStamp("abc", "ababc") == [0, 2]
        assert self.movesToStamp("ab", "aa") == []
