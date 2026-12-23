# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1400-1499/1471.The%20k%20Strongest%20Values%20in%20an%20Array


class Solution:
    def getStrongest(self, arr: list[int], k: int) -> list[int]:
        arr.sort()
        m = arr[(len(arr) - 1) >> 1]
        arr.sort(key=lambda x: (-abs(x - m), -x))
        return arr[:k]

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(n)

        assert self.getStrongest([1, 2, 3, 4, 5], 2) == [5, 1]
        assert self.getStrongest([1, 1, 3, 5, 5], 2) == [5, 5]
        assert self.getStrongest([6, 7, 11, 7, 6, 8], 5) == [11, 8, 6, 6, 7]
