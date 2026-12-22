# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1324.Print%20Words%20Vertically


class Solution:
    def printVertically(self, s: str) -> list[str]:
        words = s.split()
        n = max(len(w) for w in words)
        ans = []
        for j in range(n):
            t = [w[j] if j < len(w) else ' ' for w in words]
            while t[-1] == ' ':
                t.pop()
            ans.append(''.join(t))
        return ans

    def run(self):
        # Time Complexity: O(n*m)
        # Space Complexity: O(n*m)

        assert self.printVertically('HOW ARE YOU') == ['HAY', 'ORO', 'WEU']
        assert self.printVertically('TO BE OR NOT TO BE') == ['TBONTB', 'OEROOE', '   T']
        assert self.printVertically('CONTEST IS COMING') == ['CIC', 'OSO', 'N M', 'T I', 'E N', 'S G', 'T']
