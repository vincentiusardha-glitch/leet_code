from itertools import accumulate


class Solution:
    def splitArray(self, nums: list[int]) -> bool:
        prefix = list(accumulate(nums, initial=0))
        n = len(nums)
        for j in range(3, n - 3):
            possible = set()
            for i in range(1, j - 1):
                if prefix[i] == prefix[j] - prefix[i + 1]:
                    possible.add(prefix[i])
            for k in range(j + 2, n - 1):
                third = prefix[k] - prefix[j + 1]
                if third in possible and third == prefix[n] - prefix[k + 1]:
                    return True
        return False

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.splitArray([1, 2, 1, 2, 1, 2, 1]) == True
        assert self.splitArray([1, 2, 3]) == False
        assert self.splitArray([1, 2, 1, 2, 1, 2, 2]) == False
        assert self.splitArray([0, 0, 0, 0, 0, 0, 0]) == True
