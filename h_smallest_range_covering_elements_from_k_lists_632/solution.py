from heapq import heappush, heappop, heapify


class Solution:
    def smallestRange(self, nums: list[list[int]]) -> list[int]:
        queue = [(row[0], i, 0) for i, row in enumerate(nums)]
        heapify(queue)
        high = max(queue)[0]
        best = [queue[0][0], high]
        while queue:
            low, i, j = heappop(queue)
            if high - low < best[1] - best[0]:
                best = [low, high]
            if j + 1 == len(nums[i]):
                break
            x = nums[i][j + 1]
            high = max(high, x)
            heappush(queue, (x, i, j + 1))
        return best

    def run(self):
        # Time Complexity: O(N log(k+1) for N entries)
        # Space Complexity: O(k)

        assert self.smallestRange([[1, 5], [4, 9]]) == [4, 5]
        assert self.smallestRange([[2], [1, 2], [2, 4]]) == [2, 2]
        assert self.smallestRange([[1, 4], [2, 5]]) == [1, 2]
