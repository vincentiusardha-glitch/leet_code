class Solution:
    def threeEqualParts(self, arr: list[int]) -> list[int]:
        ones = [i for i, x in enumerate(arr) if x]
        if not ones:
            return [0, 2]
        k, r = divmod(len(ones), 3)
        if r:
            return [-1, -1]
        a, b, c = ones[0], ones[k], ones[2 * k]
        length = len(arr) - c
        if (
            a + length <= b
            and b + length <= c
            and arr[a : a + length] == arr[b : b + length] == arr[c:]
        ):
            return [a + length - 1, b + length]
        return [-1, -1]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.threeEqualParts([1, 0, 1, 0, 1]) == [0, 3]
        assert self.threeEqualParts([1, 1, 1, 1]) == [-1, -1]
        assert self.threeEqualParts([0, 0, 0]) == [0, 2]
        assert self.threeEqualParts([1, 0, 1, 0, 1, 0]) == [1, 4]
