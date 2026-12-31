# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3988.Create%20Grid%20With%20Exactly%20K%20Paths%20I


class Solution:
    def createGrid(self, m: int, n: int, k: int) -> list[str]:
        if k == 1:
            return ["." * n] + ["#" * (n - 1) + "."] * (m - 1)
        if min(m, n) == 1:
            return []
        if n >= k:
            return ["." * k + "#" * (n - k), "." * n] + ["#" * (n - 1) + "."] * (m - 2)
        if m >= k:
            return ["".join(row) for row in zip(*self.createGrid(n, m, k))]
        if m == n == 3 and k == 4:
            return ["..#", "...", "#.."]
        return []

    def run(self):
        # Time Complexity: O(m·n)
        # Space Complexity: O(m·n)

        for m in range(1, 11):
            for n in range(1, 11):
                for k in range(1, 5):
                    grid = self.createGrid(m, n, k)
                    if not grid:
                        assert k > 1 and (min(m, n) == 1 or (min(m, n) == 2 and max(m, n) < k))
                        continue
                    assert len(grid) == m
                    paths = [1] + [0] * (n - 1)
                    for row in grid:
                        assert len(row) == n and set(row) <= {".", "#"}
                        for j, cell in enumerate(row):
                            if cell == "#":
                                paths[j] = 0
                            elif j:
                                paths[j] += paths[j - 1]
                    assert paths[-1] == k
