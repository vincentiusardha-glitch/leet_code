from functools import cache


class Solution:
    def findMinStep(self, board: str, hand: str) -> int:
        def collapse(row: str) -> str:
            while row:
                start = 0
                for end in range(1, len(row) + 1):
                    if end < len(row) and row[end] == row[start]:
                        continue
                    if end - start >= 3:
                        row = row[:start] + row[end:]
                        break
                    start = end
                else:
                    break
            return row

        @cache
        def solve(row: str, balls: str) -> int:
            if not row:
                return 0
            if any(row.count(c) + balls.count(c) < 3 for c in set(row)):
                return 6
            best = 6
            for i, c in enumerate(balls):
                if i and balls[i - 1] == c:
                    continue
                for j, current in enumerate(row):
                    if j and row[j - 1] == c:
                        continue
                    # Extend a matching run or split a pair for a later cascade.
                    if c != current and not (j and row[j - 1] == current):
                        continue
                    nxt = collapse(row[:j] + c + row[j:])
                    best = min(best, 1 + solve(nxt, balls[:i] + balls[i + 1 :]))
            return best

        steps = solve(board, "".join(sorted(hand)))
        return steps if steps <= len(hand) else -1

    def run(self):
        # Time Complexity: O(S * h * (n+h)^3) for S states, n board balls and h hand balls
        # Space Complexity: O(S * (n+h))

        assert self.findMinStep("WRRBBW", "RB") == -1
        assert self.findMinStep("WWRRBBWW", "WRBRW") == 2
        assert self.findMinStep("G", "GGGGG") == 2
        assert self.findMinStep("RBYYBBRRB", "YRBGB") == 3
        assert self.findMinStep("RRWWRRBBRR", "WB") == 2
