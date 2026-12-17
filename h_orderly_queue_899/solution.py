class Solution:
    def orderlyQueue(self, s: str, k: int) -> str:
        if k > 1:
            return "".join(sorted(s))
        return min(s[i:] + s[:i] for i in range(len(s)))

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.orderlyQueue("cba", 1) == "acb"
        assert self.orderlyQueue("cba", 2) == "abc"
        assert self.orderlyQueue("a", 1) == "a"
