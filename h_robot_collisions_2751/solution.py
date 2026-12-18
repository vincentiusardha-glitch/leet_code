# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2751.Robot%20Collisions


class Solution:
    def survivedRobotsHealths(
        self, positions: list[int], healths: list[int], directions: str
    ) -> list[int]:
        idx = sorted(range(len(positions)), key=lambda i: positions[i])
        stk = []

        for i in idx:
            if directions[i] == "R":
                stk.append(i)
                continue

            while stk and healths[i]:
                j = stk[-1]
                if healths[j] > healths[i]:
                    healths[j] -= 1
                    healths[i] = 0
                elif healths[j] < healths[i]:
                    healths[i] -= 1
                    healths[j] = 0
                    stk.pop()
                else:
                    healths[i] = healths[j] = 0
                    stk.pop()
                    break

        return [h for h in healths if h > 0]

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.survivedRobotsHealths(
            [5, 4, 3, 2, 1], [2, 17, 9, 15, 10], "RRRRR"
        ) == [2, 17, 9, 15, 10]
        assert self.survivedRobotsHealths([3, 5, 2, 6], [10, 10, 15, 12], "RLRL") == [
            14
        ]
        assert self.survivedRobotsHealths([1, 2, 5, 6], [10, 10, 11, 11], "RLRL") == []
