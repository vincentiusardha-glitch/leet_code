# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3600-3699/3670.Maximum%20Product%20of%20Two%20Integers%20With%20No%20Common%20Bits


class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        size = 1 << max(nums).bit_length()
        best = [0] * size
        for x in nums:
            best[x] = x
        bit = 1
        while bit < size:
            for start in range(bit, size, bit * 2):
                for i in range(start, start + bit):
                    if best[i - bit] > best[i]:
                        best[i] = best[i - bit]
            bit *= 2
        return max(x * best[size - 1 - x] for x in nums)

    def run(self):
        # Time Complexity: O(M*log(M)+n)
        # Space Complexity: O(M)

        assert self.maxProduct([1, 2, 3, 4, 5, 6, 7]) == 12
        assert self.maxProduct([5, 6, 4]) == 0
        assert self.maxProduct([64, 8, 32]) == 2048
