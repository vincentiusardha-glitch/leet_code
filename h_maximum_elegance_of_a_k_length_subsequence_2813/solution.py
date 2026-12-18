# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2800-2899/2813.Maximum%20Elegance%20of%20a%20K-Length%20Subsequence


class Solution:
    def findMaximumElegance(self, items: list[list[int]], k: int) -> int:
        items.sort(key=lambda x: -x[0])
        tot = 0
        vis = set()
        dup = []
        for p, c in items[:k]:
            tot += p
            if c not in vis:
                vis.add(c)
            else:
                dup.append(p)
        ans = tot + len(vis) ** 2
        for p, c in items[k:]:
            if c in vis or not dup:
                continue
            vis.add(c)
            tot += p - dup.pop()
            ans = max(ans, tot + len(vis) ** 2)
        return ans

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.findMaximumElegance([[3, 2], [5, 1], [10, 1]], 2) == 17
        assert self.findMaximumElegance([[3, 1], [3, 1], [2, 2], [5, 3]], 3) == 19
        assert self.findMaximumElegance([[1, 1], [2, 1], [3, 1]], 3) == 7
