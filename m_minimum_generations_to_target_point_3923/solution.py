# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3923.Minimum%20Generations%20to%20Target%20Point


class Solution:
    def minGenerations(self, points: list[list[int]], target: list[int]) -> int:
        seen = set(map(tuple, points))
        frontier = seen.copy()
        generation = 0
        while frontier:
            if tuple(target) in frontier:
                return generation
            new = set()
            for x, y, z in frontier:
                for a, b, c in seen:
                    new.add(((x + a) // 2, (y + b) // 2, (z + c) // 2))
            frontier = new - seen
            seen.update(frontier)
            generation += 1
        return -1

    def run(self):
        # Time Complexity: O(P²)
        # Space Complexity: O(P)

        assert self.minGenerations([[0, 0, 0], [6, 6, 6]], [3, 3, 3]) == 1
        assert self.minGenerations([[0, 0, 0], [5, 5, 5]], [1, 1, 1]) == 2
        assert self.minGenerations([[0, 0, 0], [2, 2, 2], [3, 3, 3]], [2, 2, 2]) == 0
        assert self.minGenerations([[1, 2, 3]], [5, 5, 5]) == -1
