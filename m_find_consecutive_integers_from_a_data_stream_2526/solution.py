# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2526.Find%20Consecutive%20Integers%20from%20a%20Data%20Stream


class DataStream:
    def __init__(self, value: int, k: int):
        self.val, self.k = value, k
        self.cnt = 0

    def consec(self, num: int) -> bool:
        self.cnt = 0 if num != self.val else self.cnt + 1
        return self.cnt >= self.k


class Solution:

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        obj = DataStream(4, 3)
        assert obj.consec(4) == False
        assert obj.consec(4) == False
        assert obj.consec(4) == True
        assert obj.consec(3) == False
