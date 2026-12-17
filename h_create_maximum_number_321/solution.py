class Solution:
    def maxNumber(self, nums1: list[int], nums2: list[int], k: int) -> list[int]:
        def pick(nums: list[int], size: int) -> list[int]:
            skip = len(nums) - size
            stack = []
            for digit in nums:
                while skip and stack and stack[-1] < digit:
                    stack.pop()
                    skip -= 1
                stack.append(digit)
            return stack[:size]

        best = []
        for size in range(max(0, k - len(nums2)), min(k, len(nums1)) + 1):
            a, b = pick(nums1, size), pick(nums2, k - size)
            candidate = []
            i = j = 0
            while i < len(a) and j < len(b):
                if a[i:] > b[j:]:
                    candidate.append(a[i])
                    i += 1
                else:
                    candidate.append(b[j])
                    j += 1
            best = max(best, candidate + a[i:] + b[j:])
        return best

    def run(self):
        # Time Complexity: O((m+n) * (m+n+k^2))
        # Space Complexity: O(m+n)

        assert self.maxNumber([3, 4, 6, 5], [9, 1, 2, 5, 8, 3], 5) == [9, 8, 6, 5, 3]
        assert self.maxNumber([6, 7], [6, 0, 4], 5) == [6, 7, 6, 0, 4]
        assert self.maxNumber([3, 9], [8, 9], 3) == [9, 8, 9]
