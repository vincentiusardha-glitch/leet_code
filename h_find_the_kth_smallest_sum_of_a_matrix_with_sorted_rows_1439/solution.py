# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1400-1499/1439.Find%20the%20Kth%20Smallest%20Sum%20of%20a%20Matrix%20With%20Sorted%20Rows


class Solution:
    def kthSmallest(self, mat: list[list[int]], k: int) -> int:
        pre = [0]
        for cur in mat:
            pre = sorted(a + b for a in pre for b in cur[:k])[:k]
        return pre[-1]

    def run(self):
        # Time Complexity: O(m*k*n* log (k*n))
        # Space Complexity: O(k*n)

        assert self.kthSmallest([[1, 3, 11], [2, 4, 6]], 5) == 7
        assert self.kthSmallest([[1, 3, 11], [2, 4, 6]], 9) == 17
        assert self.kthSmallest([[1, 10, 10], [1, 4, 5], [2, 3, 6]], 7) == 9
