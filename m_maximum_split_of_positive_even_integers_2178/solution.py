# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2178.Maximum%20Split%20of%20Positive%20Even%20Integers


class Solution:
    def maximumEvenSplit(self, finalSum: int) -> list[int]:
        if finalSum & 1:
            return []
        ans = []
        i = 2
        while i <= finalSum:
            finalSum -= i
            ans.append(i)
            i += 2
        ans[-1] += finalSum
        return ans

    def run(self):
        # Time Complexity: O(sqrt(finalSum))
        # Space Complexity: O(1)

        assert self.maximumEvenSplit(7) == []
        for total, count in [(12, 3), (28, 4)]:
            parts = self.maximumEvenSplit(total)
            assert len(parts) == len(set(parts)) == count and sum(parts) == total
            assert all(x > 0 and x % 2 == 0 for x in parts)
