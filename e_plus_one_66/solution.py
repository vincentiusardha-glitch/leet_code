class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        # more efficient
        for i in range(len(digits)-1,-1,-1):
            if digits[i]<9:
                digits[i] += 1
                return digits
            digits[i] = 0
        return [1]+digits

        # first answer, but not efficient
        # from collections import deque
        # n = len(digits)
        # result = deque()
        # adder = 1
        # for i in range(n-1,-1,-1):
        #     curr_n = digits[i]
        #     last_val = curr_n + adder
        #     if last_val>=10:
        #         last_val = last_val % 10
        #         adder = 1
        #     else:
        #         adder = 0
        #     result.appendleft(last_val)
        # if adder > 0: result.appendleft(adder)
        # return list(result)

    def run(self):
        test_case = [([1,2,3], [1,2,4]),([4,3,2,1],[4,3,2,2]), ([9,9,9,9], [1,0,0,0,0]), ([9],[1,0])]
        for digits, result in test_case:
            assert self.plusOne(digits) == result