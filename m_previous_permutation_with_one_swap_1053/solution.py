# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1053.Previous%20Permutation%20With%20One%20Swap


class Solution:
    def prevPermOpt1(self, arr: list[int]) -> list[int]:
        n = len(arr)
        for i in range(n - 1, 0, -1):
            if arr[i - 1] > arr[i]:
                for j in range(n - 1, i - 1, -1):
                    if arr[j] < arr[i - 1] and arr[j] != arr[j - 1]:
                        arr[i - 1], arr[j] = arr[j], arr[i - 1]
                        return arr
        return arr

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.prevPermOpt1([3, 2, 1]) == [3, 1, 2]
        assert self.prevPermOpt1([1, 1, 5]) == [1, 1, 5]
        assert self.prevPermOpt1([1, 9, 4, 6, 7]) == [1, 7, 4, 6, 9]
