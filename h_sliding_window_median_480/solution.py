class Solution:
    def medianSlidingWindow(self, nums: list[int], k: int) -> list[float]:
        values = sorted(set(nums))
        rank = {x: i for i, x in enumerate(values, 1)}
        tree = [0] * (len(values) + 1)

        def update(x: int, delta: int) -> None:
            i = rank[x]
            while i < len(tree):
                tree[i] += delta
                i += i & -i

        def select(order: int) -> int:
            # Find the last prefix with fewer than order elements.
            pos = 0
            bit = 1 << (len(values).bit_length() - 1)
            while bit:
                nxt = pos + bit
                if nxt < len(tree) and tree[nxt] < order:
                    pos = nxt
                    order -= tree[nxt]
                bit >>= 1
            return values[pos]

        result = []
        for i, x in enumerate(nums):
            update(x, 1)
            if i >= k:
                update(nums[i - k], -1)
            if i >= k - 1:
                result.append((select((k + 1) // 2) + select(k // 2 + 1)) / 2)
        return result

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.medianSlidingWindow([1, 3, -1, -3, 5, 3, 6, 7], 3) == [
            1,
            -1,
            -1,
            3,
            5,
            6,
        ]
        assert self.medianSlidingWindow([1, 4], 2) == [2.5]
        assert self.medianSlidingWindow([2, 2, 2], 2) == [2, 2]
        assert self.medianSlidingWindow([-1, 1], 1) == [-1, 1]
