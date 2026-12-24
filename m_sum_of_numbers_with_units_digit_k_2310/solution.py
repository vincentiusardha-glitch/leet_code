# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2310.Sum%20of%20Numbers%20With%20Units%20Digit%20K


class Solution:
    def minimumNumbers(self, num: int, k: int) -> int:
        if num == 0:
            return 0
        for i in range(1, num + 1):
            if (t := num - k * i) >= 0 and t % 10 == 0:
                return i
        return -1

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minimumNumbers(58, 9) == 2
        assert self.minimumNumbers(37, 2) == -1
        assert self.minimumNumbers(0, 7) == 0
