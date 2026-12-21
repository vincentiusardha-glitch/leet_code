# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0900-0999/0957.Prison%20Cells%20After%20N%20Days


class Solution:
    def prisonAfterNDays(self, cells: list[int], n: int) -> list[int]:
        history = []
        seen = {}
        state = tuple(cells)
        while len(history) < n:
            if state in seen:
                start = seen[state]
                period = len(history) - start
                return list(history[start + (n - start) % period])
            seen[state] = len(history)
            history.append(state)
            state = (0,) + tuple(int(a == b) for a, b in zip(state, state[2:])) + (0,)
        return list(state)

    def run(self):
        # Time Complexity: O(min(n,256))
        # Space Complexity: O(256)

        assert self.prisonAfterNDays([0, 1, 0, 1, 1, 0, 0, 1], 7) == [0, 0, 1, 1, 0, 0, 0, 0]
        assert self.prisonAfterNDays([1, 0, 0, 1, 0, 0, 1, 0], 1000000000) == [0, 0, 1, 1, 1, 1, 1, 0]
