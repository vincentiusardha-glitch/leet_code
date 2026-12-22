# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0900-0999/0969.Pancake%20Sorting


class Solution:
    def pancakeSort(self, arr: list[int]) -> list[int]:
        def reverse(arr, j):
            i = 0
            while i < j:
                arr[i], arr[j] = arr[j], arr[i]
                i, j = i + 1, j - 1

        n = len(arr)
        ans = []
        for i in range(n - 1, 0, -1):
            j = i
            while j > 0 and arr[j] != i + 1:
                j -= 1
            if j < i:
                if j > 0:
                    ans.append(j + 1)
                    reverse(arr, j)
                ans.append(i + 1)
                reverse(arr, i)
        return ans

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        nums = [3,2,4,1]
        flips = self.pancakeSort(nums[:])
        assert len(flips) <= 40 and all(1 <= k <= 4 for k in flips)
        for k in flips:
            nums[:k] = reversed(nums[:k])
        assert nums == [1,2,3,4]
