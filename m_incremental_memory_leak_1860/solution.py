# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1860.Incremental%20Memory%20Leak


class Solution:
    def memLeak(self, memory1: int, memory2: int) -> list[int]:
        i = 1
        while i <= max(memory1, memory2):
            if memory1 >= memory2:
                memory1 -= i
            else:
                memory2 -= i
            i += 1
        return [i, memory1, memory2]

    def run(self):
        # Time Complexity: O(sqrt(m+n))
        # Space Complexity: O(1)

        assert self.memLeak(2, 2) == [3, 1, 0]
        assert self.memLeak(8, 11) == [6, 0, 4]
