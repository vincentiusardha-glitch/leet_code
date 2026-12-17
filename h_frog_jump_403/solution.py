class Solution:
    def canCross(self, stones: list[int]) -> bool:
        jumps = {x: set() for x in stones}
        jumps[0].add(0)
        for x in stones:
            for k in jumps[x]:
                for step in (k - 1, k, k + 1):
                    if step > 0 and x + step in jumps:
                        jumps[x + step].add(step)
        return bool(jumps[stones[-1]])

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n^2)

        assert self.canCross([0, 1, 3, 5, 6, 8, 12, 17]) == True
        assert self.canCross([0, 1, 2, 3, 4, 8, 9, 11]) == False
        assert self.canCross([0, 2]) == False
