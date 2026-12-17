class Solution:
    def countSmaller(self, nums: list[int]) -> list[int]:
        rank = {x: i for i, x in enumerate(sorted(set(nums)), 1)}
        tree = [0] * (len(rank) + 1)
        result = []
        for x in reversed(nums):
            i = rank[x] - 1
            total = 0
            while i:
                total += tree[i]
                i -= i & -i
            result.append(total)
            i = rank[x]
            while i < len(tree):
                tree[i] += 1
                i += i & -i
        return result[::-1]

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.countSmaller([5, 2, 6, 1]) == [2, 1, 1, 0]
        assert self.countSmaller([-1, -1]) == [0, 0]
        assert self.countSmaller([3, 2, 1]) == [2, 1, 0]
