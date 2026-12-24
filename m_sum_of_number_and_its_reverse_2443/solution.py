# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2443.Sum%20of%20Number%20and%20Its%20Reverse


class Solution:
    def sumOfNumberAndReverse(self, num: int) -> bool:
        return any(k + int(str(k)[::-1]) == num for k in range(num + 1))

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(log(n))

        assert self.sumOfNumberAndReverse(443) == True
        assert self.sumOfNumberAndReverse(63) == False
        assert self.sumOfNumberAndReverse(181) == True
