class Solution:
    def distinctSubseqII(self, s: str) -> int:
        ending = {}
        total = 0
        for c in s:
            new = total + 1
            total = (total + new - ending.get(c, 0)) % 1000000007
            ending[c] = new
        return total

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1 for lowercase alphabet)

        assert self.distinctSubseqII("abc") == 7
        assert self.distinctSubseqII("aaa") == 3
        assert self.distinctSubseqII("aba") == 6
