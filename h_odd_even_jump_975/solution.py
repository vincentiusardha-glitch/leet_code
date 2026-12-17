class Solution:
    def oddEvenJumps(self, arr: list[int]) -> int:
        n = len(arr)

        def targets(sign: int) -> list[int]:
            result = [-1] * n
            stack = []
            for i in sorted(range(n), key=lambda j: sign * arr[j]):
                while stack and stack[-1] < i:
                    result[stack.pop()] = i
                stack.append(i)
            return result

        up, down = targets(1), targets(-1)
        odd = [False] * n
        even = [False] * n
        odd[-1] = even[-1] = True
        for i in reversed(range(n - 1)):
            if up[i] >= 0:
                odd[i] = even[up[i]]
            if down[i] >= 0:
                even[i] = odd[down[i]]
        return sum(odd)

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.oddEvenJumps([10, 13, 12, 14, 15]) == 2
        assert self.oddEvenJumps([2, 3, 1, 1, 4]) == 3
        assert self.oddEvenJumps([5, 1, 3, 4, 2]) == 3
        assert self.oddEvenJumps([1]) == 1
